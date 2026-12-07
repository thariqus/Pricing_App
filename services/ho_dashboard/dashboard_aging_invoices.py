from flask import request

from repository.ho_dashboard.get_dashboard_aging_invoices import get_dashboard_aging_invoices_data
from repository.query import AGING_BUCKETS
from services.ho_dashboard.dashboard_aging import LABELS
from utils.ho_dashboard_buckets import cache_extra
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import DashboardBadRequest, build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

MAX_ROWS = 500


@dashboard_endpoint
def get_dashboard_aging_invoices():
    """Sales invoices that make up one Outstanding Aging bar (same filters and basis as /aging)."""
    bucket = request.args.get("bucket", "")
    if bucket not in AGING_BUCKETS:
        raise DashboardBadRequest("Unknown aging bucket")
    filters = build_dashboard_filters(request.args)
    rows = cached(
        "aging_invoices", {**filters, "bucket": bucket},
        lambda: get_dashboard_aging_invoices_data(filters, bucket), cache_extra(filters["end"]),
    )
    total = sum(float(r["amount"] or 0) for r in rows)
    return {
        "as_of": filters["end"].isoformat(),
        "bucket": bucket,
        "label": LABELS[bucket],
        "count": len(rows),
        "truncated": len(rows) > MAX_ROWS,
        "total": round(total, 2),
        "invoices": [
            {
                "invoice": r["invoice"],
                "customer": r["customer_name"],
                "posting_date": r["posting_date"].isoformat(),
                "due_date": r["due_date"].isoformat() if r["due_date"] else None,
                "age_days": r["age_days"],
                "site": r["site"],
                "channel": r["channel"],
                "grand_total": round(float(r["grand_total"] or 0), 2),
                "outstanding": round(float(r["amount"] or 0), 2),
            }
            for r in rows[:MAX_ROWS]
        ],
    }
