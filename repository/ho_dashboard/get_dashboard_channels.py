from collections import defaultdict

from repository.query import (
    DASHBOARD_CHANNEL_COLLECTED_SQL,
    DASHBOARD_CHANNEL_OUTSTANDING_SQL,
    DASHBOARD_CHANNEL_SALES_SQL,
    select_dashboard_channel_trend,
)
from repository.warehouse_connection import get_connection


def get_dashboard_channel_rows(filters):
    """{(site, channel): {sales, invoices, returned, return_invoices, collected, outstanding}}."""
    out = defaultdict(lambda: {"sales": 0.0, "invoices": 0, "returned": 0.0, "return_invoices": 0, "collected": 0.0, "outstanding": 0.0})
    with get_connection() as conn:
        for r in conn.execute(DASHBOARD_CHANNEL_SALES_SQL, filters).fetchall():
            d = out[(r["site"], r["channel"])]
            d["sales"] += float(r["amount"] or 0)
            d["invoices"] += int(r["invoices"] or 0)
            d["returned"] += float(r["returned"] or 0)
            d["return_invoices"] += int(r["return_invoices"] or 0)
        for r in conn.execute(DASHBOARD_CHANNEL_COLLECTED_SQL, filters).fetchall():
            out[(r["site"], r["channel"])]["collected"] += float(r["amount"] or 0)
        for r in conn.execute(DASHBOARD_CHANNEL_OUTSTANDING_SQL, filters).fetchall():
            out[(r["site"], r["channel"])]["outstanding"] += float(r["amount"] or 0)
    return dict(out)


def get_dashboard_channel_trend_rows(filters, granularity):
    """[(bucket, channel, net sales)]."""
    with get_connection() as conn:
        rows = conn.execute(select_dashboard_channel_trend(granularity), filters).fetchall()
    return [(r["bucket"], r["channel"], float(r["amount"] or 0)) for r in rows]
