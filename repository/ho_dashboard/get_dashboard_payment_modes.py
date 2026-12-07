from repository.query import DASHBOARD_PAYMENT_MODES_SQL
from repository.warehouse_connection import get_connection


def get_dashboard_payment_mode_rows(filters):
    """[(customer, 'HH', mode, amount)] for the range / Customer / Item filters."""
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_PAYMENT_MODES_SQL, filters).fetchall()
    return [(r["customer_name"], r["bucket"], r["method"], float(r["amount"] or 0)) for r in rows]
