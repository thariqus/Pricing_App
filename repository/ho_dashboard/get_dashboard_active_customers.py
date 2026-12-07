from repository.query import DASHBOARD_ACTIVE_CUSTOMERS_TOTAL_SQL, select_dashboard_active_customers
from repository.warehouse_connection import get_connection


def get_dashboard_active_customers_data(filters, granularity):
    """({bucket: {"customers", "invoices"}}, distinct customers over the whole range)."""
    sql = select_dashboard_active_customers(granularity)
    with get_connection() as conn:
        rows = conn.execute(sql, filters).fetchall()
        total = conn.execute(DASHBOARD_ACTIVE_CUSTOMERS_TOTAL_SQL, filters).fetchone()["customers"]
    return (
        {r["bucket"]: {"customers": int(r["customers"]), "invoices": int(r["invoices"])} for r in rows},
        int(total or 0),
    )
