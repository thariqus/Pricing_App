from flask import request

from repository.ho_dashboard.get_dashboard_active_customers import get_dashboard_active_customers_data
from utils.ho_dashboard_buckets import build_buckets, cache_extra, parse_granularity
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_active_customers():
    """Customers who bought, per bucket (distinct per bucket), plus distinct customers over the whole range."""
    filters = build_dashboard_filters(request.args)
    granularity = parse_granularity(request.args)
    data, total = cached(
        "active_customers",
        {**filters, "granularity": granularity},
        lambda: get_dashboard_active_customers_data(filters, granularity),
        cache_extra(filters["end"]),
    )
    points = []
    for bucket in build_buckets(filters["start"], filters["end"], granularity):
        row = data.get(bucket, {"customers": 0, "invoices": 0})
        points.append({"bucket": bucket, "customers": row["customers"], "invoices": row["invoices"]})
    peak = max(points, key=lambda p: p["customers"]) if points else None
    return {
        "granularity": granularity,
        "points": points,
        "totals": {
            "customers": total,
            "peak": peak["customers"] if peak else 0,
            "peak_bucket": peak["bucket"] if peak and peak["customers"] else None,
            "average": round(sum(p["customers"] for p in points) / len(points), 1) if points else 0,
        },
    }
