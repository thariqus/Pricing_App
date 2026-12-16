from flask import jsonify
import psycopg
from psycopg.rows import dict_row
from psycopg_pool import PoolTimeout
from psycopg.rows import dict_row
from repository.warehouse_connection import get_connection
from repository.query import select_stock_variation_report
from utils.report_filters import format_rows
from utils.log_error import logger
from data.structure.stock_variation_report import STOCK_VARIATION_REPORT_COLUMNS
def get_stock_variation_report_data(filters):
    try:
        sql, params = select_stock_variation_report(filters)
        with get_connection() as conn:
            with conn.cursor(row_factory=dict_row) as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        data = format_rows(rows)
        return jsonify({
            "status": "success",
            "count": len(data),
            "columns": STOCK_VARIATION_REPORT_COLUMNS,
            "data": data
        }), 200

    except (PoolTimeout, psycopg.OperationalError):
        logger.exception("Warehouse connection error while fetching stock variation report")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except psycopg.Error:
        logger.exception("Database error while fetching stock variation report")
        return jsonify({"status": "error", "message": "Database error"}), 500
    except Exception:
        logger.exception("Unexpected error while fetching stock variation report")
        return jsonify({"status": "error", "message": "Something went wrong"}), 500