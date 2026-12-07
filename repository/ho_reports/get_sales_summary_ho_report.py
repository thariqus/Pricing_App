from flask import jsonify
import psycopg
from psycopg_pool import PoolTimeout
from repository.warehouse_connection import get_connection
from repository.query import select_sales_summary_ho_report
from utils.report_filters import format_rows
from utils.log_error import logger
from data.structure.sales_summary_ho_report_fields import SALES_SUMMARY_HO_REPORT_COLUMNS


def get_sales_summary_ho_report_data(filters):
    try:
        sql, params = select_sales_summary_ho_report(filters)
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        data = format_rows(rows)
        return jsonify(
            {
                "status": "success",
                "count": len(data),
                "columns": SALES_SUMMARY_HO_REPORT_COLUMNS,
                "data": data,
                "totals": {
                    "amount": round(sum(r["amount"] or 0 for r in data), 2),
                    "vat_amount": round(sum(r["vat_amount"] or 0 for r in data), 2),
                    "total_amount": round(sum(r["total_amount"] or 0 for r in data), 2),
                },
            }
        ), 200
    except (PoolTimeout, psycopg.OperationalError):
        logger.exception("Warehouse connection error while fetching sales summary HO report")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except psycopg.Error:
        logger.exception("Database error while fetching sales summary HO report")
        return jsonify({"status": "error", "message": "Database error"}), 500
    except Exception:
        logger.exception("Unexpected error while fetching sales summary HO report")
        return jsonify({"status": "error", "message": "Something went wrong"}), 500
