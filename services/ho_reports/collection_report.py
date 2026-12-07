from datetime import date
from flask import request, jsonify
from utils.report_filters import build_collection_filters
from repository.ho_reports.get_collection_report import get_collection_report_data

def get_collection_report():
    filters = build_collection_filters(request.args)
    for key in ("from_date", "to_date"):
        if filters[key]:
            try:
                date.fromisoformat(filters[key])
            except ValueError:
                return jsonify({
                    "status": "error",
                    "message": f"{key} must be in YYYY-MM-DD format"
                }), 400
    return get_collection_report_data(filters)