from datetime import date
from flask import request, jsonify
from utils.report_filters import build_stock_variation_filters
from repository.ho_reports.get_stock_variation_report import get_stock_variation_report_data
MAX_FILTER_VALUE_LENGTH = 140

def get_stock_variation_report():
    filters = build_stock_variation_filters(request.args)
    for key in ("warehouses", "item_codes"):
        for value in filters[key]:
            if len(value) > MAX_FILTER_VALUE_LENGTH:
                return jsonify({
                    "status": "error",
                    "message": f"{key} values must be {MAX_FILTER_VALUE_LENGTH} characters or fewer"
                }), 400
    return get_stock_variation_report_data(filters)