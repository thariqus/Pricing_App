from collections import defaultdict

from flask import request

from repository.ho_dashboard.get_dashboard_payment_modes import get_dashboard_payment_mode_rows
from repository.query import PAYMENT_MODES
from utils.ho_dashboard_buckets import cache_extra
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import DashboardBadRequest, build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

DEFAULT_LIMIT, MAX_LIMIT = 10, 25


@dashboard_endpoint
def get_dashboard_payment_modes():
    """Payments received split by mode: overall, by hour of day, and for the top customers."""
    filters = build_dashboard_filters(request.args)
    try:
        limit = int(request.args.get("limit", DEFAULT_LIMIT))
    except ValueError:
        raise DashboardBadRequest("limit must be a whole number")
    limit = max(1, min(limit, MAX_LIMIT))

    rows = cached("payment_modes", filters, lambda: get_dashboard_payment_mode_rows(filters), cache_extra(filters["end"]))

    by_mode = defaultdict(float)
    by_hour = defaultdict(lambda: defaultdict(float))
    by_customer = defaultdict(lambda: defaultdict(float))
    for customer, hour, mode, amount in rows:
        by_mode[mode] += amount
        by_hour[hour][mode] += amount
        by_customer[customer][mode] += amount

    total = sum(by_mode.values())
    modes = [m for m in PAYMENT_MODES if by_mode.get(m)]  # only modes that have payments
    r2 = lambda d: {m: round(d.get(m, 0.0), 2) for m in modes}

    hours = []
    for h in range(24):
        d = by_hour.get(f"{h:02d}", {})
        hours.append({"hour": f"{h:02d}:00", "total": round(sum(d.values()), 2), "by_mode": r2(d)})

    ranked = sorted(by_customer.items(), key=lambda kv: (-sum(kv[1].values()), kv[0]))
    customers = [
        {"customer": name, "total": round(sum(d.values()), 2), "by_mode": r2(d)} for name, d in ranked[:limit]
    ]
    return {
        "modes": modes,
        "totals": {
            "amount": round(total, 2),
            "by_mode": r2(by_mode),
            "share": {m: round(by_mode.get(m, 0.0) / total * 100, 1) if total else 0.0 for m in modes},
            "customers": len(by_customer),
        },
        "hours": hours,
        "customers": customers,
    }
