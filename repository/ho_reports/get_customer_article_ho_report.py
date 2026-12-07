from flask import jsonify
import psycopg
from psycopg_pool import PoolTimeout
from repository.warehouse_connection import get_connection
from repository.query import select_customer_article_ho_report
from utils.report_filters import format_rows
from utils.log_error import logger
from data.structure.customer_article_ho_report_fields import CUSTOMER_ARTICLE_HO_REPORT_COLUMNS


def get_customer_article_ho_report_data(filters):
    try:
        sql, params = select_customer_article_ho_report(filters)
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        data = format_rows(rows)
        return jsonify(
            {
                "status": "success",
                "count": len(data),
                "columns": CUSTOMER_ARTICLE_HO_REPORT_COLUMNS,
                "data": data,
                "totals": {
                    "qty": round(sum(r["qty"] or 0 for r in data), 2),
                    "gross_amount": round(sum(r["gross_amount"] or 0 for r in data), 2),
                    "discount_amount": round(sum(r["discount_amount"] or 0 for r in data), 2),
                    "net_amount": round(sum(r["net_amount"] or 0 for r in data), 2),
                },
            }
        ), 200
    except (PoolTimeout, psycopg.OperationalError):
        logger.exception("Warehouse connection error while fetching customer article HO report")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except psycopg.Error:
        logger.exception("Database error while fetching customer article HO report")
        return jsonify({"status": "error", "message": "Database error"}), 500
    except Exception:
        logger.exception("Unexpected error while fetching customer article HO report")
        return jsonify({"status": "error", "message": "Something went wrong"}), 500
