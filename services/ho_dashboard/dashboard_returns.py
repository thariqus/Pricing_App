from flask import request

from repository.ho_dashboard.get_dashboard_returns import get_dashboard_returns_data
from utils.ho_dashboard_buckets import build_buckets, cache_extra, parse_granularity
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_returns():
    """Returns per bucket (value as a positive amount + count), with running cumulative value."""
    filters = build_dashboard_filters(request.args)
    granularity = parse_granularity(request.args)

    data = cached(
        "returns",
        {**filters, "granularity": granularity},
        lambda: get_dashboard_returns_data(filters, granularity),
        cache_extra(filters["end"]),
    )

    cumulative, total_invoices, points = 0.0, 0, []
    for bucket in build_buckets(filters["start"], filters["end"], granularity):
        row = data.get(bucket, {"amount": 0.0, "invoices": 0})
        cumulative += row["amount"]
        total_invoices += row["invoices"]
        points.append(
            {
                "bucket": bucket,
                "amount": round(row["amount"], 2),
                "invoices": row["invoices"],
                "cumulative": round(cumulative, 2),
            }
        )
    return {
        "granularity": granularity,
        "totals": {"amount": round(cumulative, 2), "invoices": total_invoices},
        "points": points,
    }
