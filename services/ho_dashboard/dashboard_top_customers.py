from flask import request

from repository.ho_dashboard.get_dashboard_top_customers import get_dashboard_customer_amounts
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_buckets import cache_extra
from utils.ho_dashboard_filters import DashboardBadRequest, build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

DEFAULT_LIMIT, MAX_LIMIT = 10, 100
SORTS = {"invoiced": "invoiced", "outstanding": "outstanding"}


@dashboard_endpoint
def get_dashboard_top_customers():
    """Top customers by net invoiced value, with what they paid and what is still open."""
    filters = build_dashboard_filters(request.args)
    try:
        limit = int(request.args.get("limit", DEFAULT_LIMIT))
    except ValueError:
        raise DashboardBadRequest("limit must be a whole number")
    limit = max(1, min(limit, MAX_LIMIT))
    sort = request.args.get("sort", "invoiced")
    if sort not in SORTS:
        raise DashboardBadRequest("sort must be 'invoiced' or 'outstanding'")

    amounts = cached(
        "top_customers", filters, lambda: get_dashboard_customer_amounts(filters), cache_extra(filters["end"])
    )

    ranked = sorted(amounts.items(), key=lambda kv: (-kv[1][SORTS[sort]], kv[0]))
    if sort == "outstanding":
        ranked = [kv for kv in ranked if kv[1]["outstanding"] > 0]  # only customers that owe something
    total_invoiced = sum(v["invoiced"] for v in amounts.values())
    customers = [
        {
            "customer": name,
            "invoiced": round(v["invoiced"], 2),
            "collected": round(v["collected"], 2),
            "outstanding": round(v["outstanding"], 2),
            "share": round(v["invoiced"] / total_invoiced * 100, 1) if total_invoiced else 0.0,
        }
        for name, v in ranked[:limit]
    ]
    total_outstanding = sum(v["outstanding"] for v in amounts.values())
    return {
        "limit": limit,
        "sort": sort,
        "customers": customers,
        "totals": {
            "customers": len(amounts),
            "invoiced": round(total_invoiced, 2),
            "collected": round(sum(v["collected"] for v in amounts.values()), 2),
            "outstanding": round(sum(v["outstanding"] for v in amounts.values()), 2),
            "top_share": round(sum(c["invoiced"] for c in customers) / total_invoiced * 100, 1) if total_invoiced else 0.0,
            "top_outstanding_share": round(sum(c["outstanding"] for c in customers) / total_outstanding * 100, 1) if total_outstanding else 0.0,
            "owing_customers": sum(1 for v in amounts.values() if v["outstanding"] > 0),
        },
    }
