from flask import request

from repository.ho_dashboard.get_dashboard_top_items import get_dashboard_item_amounts
from utils.ho_dashboard_buckets import cache_extra
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import DashboardBadRequest, build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

DEFAULT_LIMIT, MAX_LIMIT = 10, 25


@dashboard_endpoint
def get_dashboard_top_items():
    """Top items by net sales, with net quantity and the number of invoices they appear on."""
    filters = build_dashboard_filters(request.args)
    try:
        limit = int(request.args.get("limit", DEFAULT_LIMIT))
    except ValueError:
        raise DashboardBadRequest("limit must be a whole number")
    limit = max(1, min(limit, MAX_LIMIT))

    amounts = cached("top_items", filters, lambda: get_dashboard_item_amounts(filters), cache_extra(filters["end"]))

    ranked = sorted(amounts.items(), key=lambda kv: (-kv[1]["amount"], kv[0]))
    total = sum(v["amount"] for v in amounts.values())
    items = [
        {
            "item": name,
            "amount": round(v["amount"], 2),
            "qty": round(v["qty"], 2),
            "invoices": v["invoices"],
            "share": round(v["amount"] / total * 100, 1) if total else 0.0,
        }
        for name, v in ranked[:limit]
    ]
    return {
        "limit": limit,
        "items": items,
        "totals": {
            "items": len(amounts),
            "amount": round(total, 2),
            "top_share": round(sum(i["amount"] for i in items) / total * 100, 1) if total else 0.0,
        },
    }
