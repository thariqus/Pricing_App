from repository.query import DASHBOARD_SALES_BY_HOUR_SQL
from repository.warehouse_connection import get_connection


def get_dashboard_sales_by_hour_data(filters):
    """{'00'..'23': net sales} summed over the selected range."""
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_SALES_BY_HOUR_SQL, filters).fetchall()
    return {r["bucket"]: float(r["amount"] or 0) for r in rows}
