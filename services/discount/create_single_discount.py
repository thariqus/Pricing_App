from flask import request, jsonify
import requests
import os
from concurrent.futures import ThreadPoolExecutor

from repository.discount.create_single_discount import create_single_discount
from data.csv_upload.discount_csv_check import check_discount_csv_items
from utils.invalid_csv_list import reject_csv_list
from utils.log_error import logger
from configration.integration_ip import SITES
from data.error_codes import SUCCESS

VALIDATION_API = os.getenv("VALIDATION_API")


def call_apis(api_name):
    url = f"{api_name}/api/items/notify_discount_stores"
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e), "api": url}


def create_single_item_discount():
    data = request.get_json(silent=True)

    # Accept one object or a list of them
    if isinstance(data, dict) and data:
        data = [data]
    if not isinstance(data, list) or not data or not all(isinstance(r, dict) for r in data):
        return jsonify({
            "status": "error",
            "message": "Request body must be a discount object or a list of them"
        }), 400

    validation_records = [
        {"item_code": item.get("item_no"), "uom": item.get("uom")}
        for item in data
    ]
    try:
        response = requests.post(VALIDATION_API, json=validation_records, timeout=60)
        response.raise_for_status()
        response_message = response.json()
    except (requests.RequestException, ValueError) as e:
        logger.exception("Validation API failed")
        return jsonify({
            "status": "error",
            "message": f"Validation service unavailable: {e}"
        }), 503

    # Checks item/UOM, dates, currency, etc. and converts dates on valid rows
    valid_data, invalid_data = check_discount_csv_items(data, response_message)

    if not valid_data:
        return jsonify({
            "status": "error",
            "message": "No valid discount records",
            "count": len(data),
            "InvalidData": invalid_data
        }), 400

    inserted = 0
    for item in valid_data:
        resp, status = create_single_discount(item)
        if status == SUCCESS:
            inserted += 1
        else:
            reason = (resp.get_json() or {}).get("message", "Could not save discount")
            invalid_data = reject_csv_list(invalid_data, reason, item)

    if inserted == 0:
        return jsonify({
            "status": "error",
            "message": "Failed to create HO discounts",
            "count": len(data),
            "InvalidData": invalid_data
        }), 500

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(executor.map(call_apis, SITES))
    failed = [r for r in results if isinstance(r, dict) and "error" in r]
    if failed:
        logger.warning("Store notification failed for %d site(s): %s", len(failed), failed)

    return jsonify({
        "status": "success",
        "message": f"{inserted} records created successfully",
        "count": len(data),
        "InvalidData": invalid_data
    }), 200