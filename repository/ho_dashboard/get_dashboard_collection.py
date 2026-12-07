from repository.warehouse_connection import get_connection
from repository.query import select_dashboard_collection


def get_dashboard_collection_data(filters, granularity):
    """{bucket: {method: amount}} of payments received (Cash / Card / Other)."""
    sql = select_dashboard_collection(granularity)
    with get_connection() as conn:
        rows = conn.execute(sql, filters).fetchall()
    out = {}
    for r in rows:
        out.setdefault(r["bucket"], {})[r["method"]] = float(r["amount"] or 0)
    return out
