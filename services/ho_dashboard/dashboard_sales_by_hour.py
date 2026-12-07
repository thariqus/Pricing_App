from repository.ho_dashboard.get_dashboard_sales_by_hour import get_dashboard_sales_by_hour_data
from utils.ho_dashboard_buckets import cache_extra
from utils.ho_dashboard_cache import cached
from flask import request
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_sales_by_hour():
    """Net sales per hour of day (00-23) over the selected range."""
    filters = build_dashboard_filters(request.args)
    amounts = cached(
        "sales_by_hour", filters, lambda: get_dashboard_sales_by_hour_data(filters), cache_extra(filters["end"])
    )
    total = sum(amounts.values())
    hours = [
        {
            "hour": f"{h:02d}:00",
            "amount": round(amounts.get(f"{h:02d}", 0.0), 2),
            "share": round(amounts.get(f"{h:02d}", 0.0) / total * 100, 1) if total else 0.0,
        }
        for h in range(24)
    ]
    peak = max(hours, key=lambda x: x["amount"])
    top3 = sum(sorted((x["amount"] for x in hours), reverse=True)[:3])
    return {
        "hours": hours,
        "totals": {
            "amount": round(total, 2),
            "peak_hour": peak["hour"],
            "peak_amount": peak["amount"],
            "peak_share": peak["share"],
            "top3_share": round(top3 / total * 100, 1) if total else 0.0,
            "active_hours": sum(1 for x in hours if x["amount"] > 0),
        },
    }
