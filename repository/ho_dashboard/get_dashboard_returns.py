from repository.warehouse_connection import get_connection
from repository.query import select_dashboard_returns


def get_dashboard_returns_data(filters, granularity):
    """{bucket: {"amount": returned value (positive), "invoices": return count}} for 'day' or 'hour' buckets."""
    sql = select_dashboard_returns(granularity)
    with get_connection() as conn:
        rows = conn.execute(sql, filters).fetchall()
    return {r["bucket"]: {"amount": float(r["amount"] or 0), "invoices": int(r["invoices"] or 0)} for r in rows}
