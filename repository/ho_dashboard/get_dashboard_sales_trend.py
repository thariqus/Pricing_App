from repository.warehouse_connection import get_connection
from repository.query import select_dashboard_sales_trend


def get_dashboard_sales_trend_data(filters, granularity):
    """{bucket: net sales amount} for granularity 'day' ('YYYY-MM-DD') or 'hour' ('YYYY-MM-DD HH:00')."""
    sql = select_dashboard_sales_trend(granularity)
    with get_connection() as conn:
        rows = conn.execute(sql, filters).fetchall()
    return {r["bucket"]: float(r["amount"] or 0) for r in rows}
