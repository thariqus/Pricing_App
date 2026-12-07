from flask import request

from repository.ho_dashboard.get_dashboard_collection import get_dashboard_collection_data
from repository.ho_dashboard.get_dashboard_sales_trend import get_dashboard_sales_trend_data
from utils.ho_dashboard_buckets import build_buckets, cache_extra, parse_granularity
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

METHODS = ("Card", "Cash", "Other")


@dashboard_endpoint
def get_dashboard_collection_trend():
    """Invoiced (net of returns, same basis as Net Sales) vs collected (payments received, by method)."""
    filters = build_dashboard_filters(request.args)
    granularity = parse_granularity(request.args)
    params = {**filters, "granularity": granularity}
    extra = cache_extra(filters["end"])

    invoiced = cached(
        "sales_trend", params, lambda: get_dashboard_sales_trend_data(filters, granularity), extra
    )
    collected = cached(
        "collection", params, lambda: get_dashboard_collection_data(filters, granularity), extra
    )

    totals_by_method = {m: 0.0 for m in METHODS}
    cum_invoiced = cum_collected = 0.0
    points = []
    for bucket in build_buckets(filters["start"], filters["end"], granularity):
        by_method = {m: collected.get(bucket, {}).get(m, 0.0) for m in METHODS}
        collected_amount = sum(by_method.values())
        invoiced_amount = invoiced.get(bucket, 0.0)
        cum_invoiced += invoiced_amount
        cum_collected += collected_amount
        for m in METHODS:
            totals_by_method[m] += by_method[m]
        points.append(
            {
                "bucket": bucket,
                "invoiced": round(invoiced_amount, 2),
                "collected": round(collected_amount, 2),
                "by_method": {m: round(v, 2) for m, v in by_method.items()},
                "gap": round(cum_invoiced - cum_collected, 2),  # running gap: still to collect (negative = ahead)
            }
        )

    methods = [m for m in METHODS if m != "Other" or totals_by_method["Other"] != 0]
    return {
        "granularity": granularity,
        "methods": methods,
        "points": points,
        "totals": {
            "invoiced": round(cum_invoiced, 2),
            "collected": round(cum_collected, 2),
            "gap": round(cum_invoiced - cum_collected, 2),
            "rate": round(cum_collected / cum_invoiced * 100, 2) if cum_invoiced else None,
            "by_method": {m: round(totals_by_method[m], 2) for m in methods},
        },
    }
