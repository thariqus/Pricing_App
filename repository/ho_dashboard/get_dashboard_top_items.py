from repository.query import DASHBOARD_ITEMS_BREAKDOWN_SQL
from repository.warehouse_connection import get_connection


def get_dashboard_item_amounts(filters):
    """{item_name: {"amount": net sales, "qty": net quantity, "invoices": count}} for the range / Customer / Item filters."""
    with get_connection() as conn:
        rows = conn.execute(DASHBOARD_ITEMS_BREAKDOWN_SQL, filters).fetchall()
    return {
        r["item_name"]: {
            "amount": float(r["amount"] or 0),
            "qty": float(r["qty"] or 0),
            "invoices": int(r["invoices"] or 0),
        }
        for r in rows
    }
