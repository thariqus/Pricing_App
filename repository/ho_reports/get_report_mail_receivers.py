from repository.mysql_connection import get_db_connection, PRICING_DB
from repository.query import select_report_mail_receivers


def get_report_mail_receivers():
    """Return the receiver mail ids from report_mail_receivers as a list."""
    con = get_db_connection(PRICING_DB)
    try:
        with con.cursor() as cur:
            cur.execute(select_report_mail_receivers())
            rows = cur.fetchall()
        return [r["mail_id"].strip() for r in rows if r["mail_id"].strip()]
    finally:
        con.close()
