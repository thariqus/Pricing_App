from collections import defaultdict

from repository.query import (
    DASHBOARD_CASHIER_OUTSTANDING_SQL,
    DASHBOARD_CASHIER_SALES_SQL,
    DASHBOARD_DRIVER_OUTSTANDING_SQL,
    DASHBOARD_DRIVER_SALES_SQL,
    select_dashboard_cashier_trend,
    select_dashboard_driver_trend,
)
from repository.warehouse_connection import get_connection

ZERO = {"sales": 0.0, "invoices": 0, "returned": 0.0, "return_invoices": 0, "outstanding": 0.0}

# one entry per grouping dimension: its sales / outstanding / trend queries
DIMENSIONS = {
    "driver": (DASHBOARD_DRIVER_SALES_SQL, DASHBOARD_DRIVER_OUTSTANDING_SQL, select_dashboard_driver_trend),
    "cashier": (DASHBOARD_CASHIER_SALES_SQL, DASHBOARD_CASHIER_OUTSTANDING_SQL, select_dashboard_cashier_trend),
}


def get_dimension_rows(kind, filters):
    """{(value, site, channel): {sales, invoices, returned, return_invoices, outstanding}}; value None = not set on the invoice."""
    sales_sql, outstanding_sql, _ = DIMENSIONS[kind]
    out = defaultdict(lambda: dict(ZERO))
    with get_connection() as conn:
        for r in conn.execute(sales_sql, filters).fetchall():
            d = out[(r["dim"], r["site"], r["channel"])]
            d["sales"] += float(r["amount"] or 0)
            d["invoices"] += int(r["invoices"] or 0)
            d["returned"] += float(r["returned"] or 0)
            d["return_invoices"] += int(r["return_invoices"] or 0)
        for r in conn.execute(outstanding_sql, filters).fetchall():
            out[(r["dim"], r["site"], r["channel"])]["outstanding"] += float(r["amount"] or 0)
    return dict(out)


def get_dimension_trend_rows(kind, filters, granularity):
    """[(bucket, value, net sales)]."""
    with get_connection() as conn:
        rows = conn.execute(DIMENSIONS[kind][2](granularity), filters).fetchall()
    return [(r["bucket"], r["channel"], float(r["amount"] or 0)) for r in rows]
