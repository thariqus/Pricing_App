from flask import jsonify
import psycopg
from psycopg_pool import PoolTimeout
from repository.warehouse_connection import get_connection
from repository.query import select_card_payment_summary
from utils.report_filters import format_rows
from utils.log_error import logger
from data.structure.credit_ho_report_fields import CARD_PAYMENT_SUMMARY_REPORT_COLUMNS

def get_card_payment_summary_report_data(filters):
    try:
        sql, params = select_card_payment_summary(filters)
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        data = format_rows(rows)
        return jsonify({
            "status": "success",
            "count": len(data),
            "columns": CARD_PAYMENT_SUMMARY_REPORT_COLUMNS,
            "data": data,
            "totals": {
                "payment_count": sum(r["payment_count"] or 0 for r in data),
                "paid_amount": round(sum(r["paid_amount"] or 0 for r in data), 2),
            },
        }), 200

    except (PoolTimeout, psycopg.OperationalError):
        logger.exception("Warehouse connection error while fetching card payment summary report")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except psycopg.Error:
        logger.exception("Database error while fetching card payment summary report")
        return jsonify({"status": "error", "message": "Database error"}), 500
    except Exception:
        logger.exception("Unexpected error while fetching card payment summary report")
        return jsonify({"status": "error", "message": "Something went wrong"}), 500