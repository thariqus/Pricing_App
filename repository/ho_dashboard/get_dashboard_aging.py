from repository.query import DASHBOARD_AGING_SQL
from repository.warehouse_connection import get_connection


def get_dashboard_aging_data(filters):
    """{bucket: outstanding amount} for the range / Customer / Item filters (age measured to the range end)."""
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_AGING_SQL, filters).fetchall()
    return {r["bucket"]: float(r["amount"] or 0) for r in rows}
