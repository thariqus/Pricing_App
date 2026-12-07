from datetime import date
from flask import request, jsonify
from utils.report_filters import build_driver_filters
from repository.ho_reports.get_driver_report import get_driver_report_data


def get_driver_report():
    filters = build_driver_filters(request.args)
    if filters["end_date"]:
        try:
            date.fromisoformat(filters["end_date"])
        except ValueError:
            return jsonify({
                "status": "error",
                "message": "end date must be in YYYY-MM-DD format"
            }), 400
    return get_driver_report_data(filters)