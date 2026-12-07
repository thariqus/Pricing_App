from repository.warehouse_connection import get_connection
from repository.query import (
    DASHBOARD_SALES_ORDERS_SQL,
    DASHBOARD_INVOICES_SQL,
    DASHBOARD_RETURNS_SQL,
    DASHBOARD_PAYMENTS_SQL,
    DASHBOARD_OUTSTANDING_SQL,
)


def _scalar(conn, sql, params):
    row = conn.execute(sql, params).fetchone()
    return list(row.values())[0] if row else None


def get_dashboard_kpis_data(filters):
    """The five KPI values for the given date range / customers / items."""
    with get_connection() as conn:
        return {
            "total_sales_orders": int(_scalar(conn, DASHBOARD_SALES_ORDERS_SQL, filters) or 0),
            "total_invoices": int(_scalar(conn, DASHBOARD_INVOICES_SQL, filters) or 0),
            "total_payments": round(float(_scalar(conn, DASHBOARD_PAYMENTS_SQL, filters) or 0), 2),
            "total_returns": int(_scalar(conn, DASHBOARD_RETURNS_SQL, filters) or 0),
            "total_outstanding": round(float(_scalar(conn, DASHBOARD_OUTSTANDING_SQL, filters) or 0), 2),
        }
