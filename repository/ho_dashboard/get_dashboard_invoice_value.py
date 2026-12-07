from repository.query import select_dashboard_invoice_value
from repository.warehouse_connection import get_connection


def get_dashboard_invoice_value_data(filters, granularity):
    """{bucket: {"amount": net sales, "invoices": non-return invoice count}} for 'day' or 'hour' buckets."""
    sql = select_dashboard_invoice_value(granularity)
    with get_connection() as conn:
        rows = conn.execute(sql, filters).fetchall()
    return {r["bucket"]: {"amount": float(r["amount"] or 0), "invoices": int(r["invoices"] or 0)} for r in rows}
