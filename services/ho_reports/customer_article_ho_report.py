from datetime import date
from flask import request, jsonify
from utils.report_filters import build_customer_article_ho_filters
from repository.ho_reports.get_customer_article_ho_report import get_customer_article_ho_report_data


def get_customer_article_ho_report():
    filters = build_customer_article_ho_filters(request.args)
    for value in filters["posting_dates"]:
        try:
            date.fromisoformat(value)
        except ValueError:
            return jsonify(
                {
                    "status": "error",
                    "message": "posting_date must be YYYY-MM-DD (use | to separate several dates)",
                }
            ), 400
    return get_customer_article_ho_report_data(filters)
