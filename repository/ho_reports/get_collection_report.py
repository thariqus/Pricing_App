from flask import jsonify
import psycopg
from psycopg_pool import PoolTimeout
from repository.warehouse_connection import get_connection
from repository.query import select_collection_report
from utils.report_filters import format_rows
from utils.log_error import logger
from data.structure.collection_report_fields import COLLECTION_REPORT_COLUMNS

def get_collection_report_data(filters):
    try:
        sql, params = select_collection_report(filters)
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql, params)
                rows = cur.fetchall()
        data = format_rows(rows)
        return jsonify({
            "status": "success",
            "count": len(data),
            "columns": COLLECTION_REPORT_COLUMNS,
            "data": data
        }), 200

    except (PoolTimeout, psycopg.OperationalError):
        logger.exception("Warehouse connection error while fetching collection report")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except psycopg.Error:
        logger.exception("Database error while fetching collection report")
        return jsonify({"status": "error", "message": "Database error"}), 500
    except Exception:
        logger.exception("Unexpected error while fetching collection report")
        return jsonify({"status": "error", "message": "Something went wrong"}), 500