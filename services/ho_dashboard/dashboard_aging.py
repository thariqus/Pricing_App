from flask import request

from repository.ho_dashboard.get_dashboard_aging import get_dashboard_aging_data
from repository.query import AGING_BUCKETS
from utils.ho_dashboard_buckets import cache_extra
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

LABELS = {"0-7": "0–7 days", "8-14": "8–14 days", "15-30": "15–30 days", "31-60": "31–60 days", "61+": "61+ days"}


@dashboard_endpoint
def get_dashboard_aging():
    """Outstanding amount per invoice-age bucket (age measured to the end of the selected range)."""
    filters = build_dashboard_filters(request.args)
    amounts = cached("aging", filters, lambda: get_dashboard_aging_data(filters), cache_extra(filters["end"]))
    total = sum(amounts.values())
    buckets = [
        {
            "bucket": b,
            "label": LABELS[b],
            "amount": round(amounts.get(b, 0.0), 2),
            "share": round(amounts.get(b, 0.0) / total * 100, 1) if total else 0.0,
        }
        for b in AGING_BUCKETS
    ]
    over_30 = sum(amounts.get(b, 0.0) for b in ("31-60", "61+"))
    return {
        "as_of": filters["end"].isoformat(),
        "buckets": buckets,
        "totals": {
            "amount": round(total, 2),
            "over_30": round(over_30, 2),
            "over_30_share": round(over_30 / total * 100, 1) if total else 0.0,
        },
    }
