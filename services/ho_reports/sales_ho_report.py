from datetime import date
from flask import request, jsonify
from utils.report_filters import build_sales_ho_filters
from repository.ho_reports.get_sales_ho_report import get_sales_ho_report_data

def get_sales_ho_report():
    filters = build_sales_ho_filters(request.args)

    for key in ("from_date", "to_date"):
        if filters[key]:
            try:
                date.fromisoformat(filters[key])
            except ValueError:
                return jsonify({
                    "status": "error",
                    "message": f"{key} must be in YYYY-MM-DD format"
                }), 400
    if filters["payment_method"] not in (None, "Credit", "Cash"):
        return jsonify({
            "status": "error",
            "message": "payment_method must be Credit or Cash"
        }), 400
    return get_sales_ho_report_data(filters)