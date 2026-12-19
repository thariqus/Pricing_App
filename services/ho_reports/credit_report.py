from datetime import date
from flask import request, jsonify
from utils.report_filters import build_card_payment_summary_filters
from repository.ho_reports.get_credit_report import get_card_payment_summary_report_data
def get_card_payment_summary_report():
    filters = build_card_payment_summary_filters(request.args)

    for key in ("from_date", "to_date"):
        if filters[key]:
            try:
                date.fromisoformat(filters[key])
            except ValueError:
                return jsonify({
                    "status": "error",
                    "message": f"{key} must be in YYYY-MM-DD format"
                }), 400

    if filters["from_date"] and filters["to_date"]:
        if date.fromisoformat(filters["from_date"]) > date.fromisoformat(filters["to_date"]):
            return jsonify({
                "status": "error",
                "message": "from_date must not be after to_date"
            }), 400

    return get_card_payment_summary_report_data(filters)