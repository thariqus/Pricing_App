from flask import request

from repository.ho_dashboard.get_dashboard_sales_trend import get_dashboard_sales_trend_data
from utils.ho_dashboard_buckets import build_buckets, cache_extra, parse_granularity
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_sales_trend():
    filters = build_dashboard_filters(request.args)
    granularity = parse_granularity(request.args)

    amounts = cached(
        "sales_trend",
        {**filters, "granularity": granularity},
        lambda: get_dashboard_sales_trend_data(filters, granularity),
        cache_extra(filters["end"]),
    )

    cumulative, points = 0.0, []
    for bucket in build_buckets(filters["start"], filters["end"], granularity):
        amount = amounts.get(bucket, 0.0)
        cumulative += amount
        points.append({"bucket": bucket, "amount": round(amount, 2), "cumulative": round(cumulative, 2)})
    return {"granularity": granularity, "points": points}
