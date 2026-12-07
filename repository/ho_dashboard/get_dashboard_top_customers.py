from repository.query import (
    DASHBOARD_COLLECTED_BY_CUSTOMER_SQL,
    DASHBOARD_INVOICED_BY_CUSTOMER_SQL,
    DASHBOARD_OUTSTANDING_BY_CUSTOMER_SQL,
)
from repository.warehouse_connection import get_connection


def get_dashboard_customer_amounts(filters):
    """{customer: {"invoiced", "collected", "outstanding"}} for the range / Customer / Item filters."""
    result = {}
    with get_connection() as conn:
        for key, sql in (
            ("invoiced", DASHBOARD_INVOICED_BY_CUSTOMER_SQL),
            ("collected", DASHBOARD_COLLECTED_BY_CUSTOMER_SQL),
            ("outstanding", DASHBOARD_OUTSTANDING_BY_CUSTOMER_SQL),
        ):
            for r in conn.execute(sql, filters).fetchall():
                name = r["customer_name"]
                if name is None:
                    continue
                result.setdefault(name, {"invoiced": 0.0, "collected": 0.0, "outstanding": 0.0})[key] = float(r["amount"] or 0)
    return result
