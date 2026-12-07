from repository.warehouse_connection import get_connection
from repository.query import (
    DASHBOARD_AVAILABLE_DATES_SQL,
    DASHBOARD_CUSTOMERS_SQL,
    DASHBOARD_ITEMS_SQL,
    DASHBOARD_SITES_SQL,
    DASHBOARD_CHANNELS_SQL,
    DASHBOARD_DRIVERS_SQL,
    DASHBOARD_CASHIERS_SQL,
)


def get_dashboard_available_dates_data():
    with get_connection() as conn:
        row = conn.execute(DASHBOARD_AVAILABLE_DATES_SQL).fetchone()
    return {
        "min_date": row["min_date"].isoformat() if row["min_date"] else None,
        "max_date": row["max_date"].isoformat() if row["max_date"] else None,
    }


def get_dashboard_customers_data(filters):
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_CUSTOMERS_SQL, filters).fetchall()
    return [r["customer_name"] for r in rows]


def get_dashboard_items_data(filters):
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_ITEMS_SQL, filters).fetchall()
    return [r["item_name"] for r in rows]


def get_dashboard_sites_data(filters):
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_SITES_SQL, filters).fetchall()
    return [r["value"] for r in rows]


def get_dashboard_drivers_data(filters):
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_DRIVERS_SQL, filters).fetchall()
    return [r["value"] for r in rows]


def get_dashboard_channels_data(filters):
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_CHANNELS_SQL, filters).fetchall()
    return [r["value"] for r in rows]


def get_dashboard_cashiers_data(filters):
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_CASHIERS_SQL, filters).fetchall()
    return [r["value"] for r in rows]
