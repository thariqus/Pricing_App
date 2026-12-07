from flask import request

from repository.ho_dashboard.get_dashboard_invoice_value import get_dashboard_invoice_value_data
from utils.ho_dashboard_buckets import build_buckets, cache_extra, parse_granularity
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_invoice_value():
    """Average invoice value (net sales / invoices) per bucket, plus the overall average."""
    filters = build_dashboard_filters(request.args)
    granularity = parse_granularity(request.args)
    data = cached(
        "invoice_value",
        {**filters, "granularity": granularity},
        lambda: get_dashboard_invoice_value_data(filters, granularity),
        cache_extra(filters["end"]),
    )

    points, total_amount, total_invoices = [], 0.0, 0
    for bucket in build_buckets(filters["start"], filters["end"], granularity):
        row = data.get(bucket, {"amount": 0.0, "invoices": 0})
        total_amount += row["amount"]
        total_invoices += row["invoices"]
        points.append(
            {
                "bucket": bucket,
                "amount": round(row["amount"], 2),
                "invoices": row["invoices"],
                "average": round(row["amount"] / row["invoices"], 2) if row["invoices"] else None,
            }
        )
    return {
        "granularity": granularity,
        "points": points,
        "totals": {
            "amount": round(total_amount, 2),
            "invoices": total_invoices,
            "average": round(total_amount / total_invoices, 2) if total_invoices else None,
        },
    }
