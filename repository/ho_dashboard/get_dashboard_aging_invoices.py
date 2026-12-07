from repository.query import DASHBOARD_AGING_INVOICES_SQL
from repository.warehouse_connection import get_connection


def get_dashboard_aging_invoices_data(filters, bucket):
    """Open invoices of one aging bucket, biggest balance first."""
    with get_connection() as conn:
        return conn.execute(DASHBOARD_AGING_INVOICES_SQL, {**filters, "bucket": bucket}).fetchall()
