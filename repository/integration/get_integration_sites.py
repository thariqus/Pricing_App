import os
import pymysql
from flask import jsonify
from repository.mysql_connection import get_db_connection
from repository.query import select_integration_sites
from utils.log_error import logger

# ERPNext (HO) database that holds Jaleel Settings
HO_DB = os.getenv("DB_HO_NAME")


def get_site_codes():
    """([site codes], error) — error is True when the HO database can't be read."""
    con = None
    cursor = None
    try:
        con = get_db_connection(HO_DB)
        cursor = con.cursor()
        cursor.execute(select_integration_sites())
        return [r["site_code"] for r in cursor.fetchall()], False
    except Exception:
        logger.exception("Unable to read integration sites")
        return [], True
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def get_integration_sites_data():
    con = None
    cursor = None
    try:
        con = get_db_connection(HO_DB)
        cursor = con.cursor()
        cursor.execute(select_integration_sites())
        rows = cursor.fetchall()
        return jsonify({
            "status": "success",
            "count": len(rows),
            "data": rows,
        }), 200

    except ConnectionError:
        logger.exception("Database connection error while fetching integration sites")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except pymysql.MySQLError:
        logger.exception("Database error while fetching integration sites")
        return jsonify({"status": "error", "message": "Database error"}), 500
    except Exception:
        logger.exception("Unexpected error while fetching integration sites")
        return jsonify({"status": "error", "message": "Something went wrong"}), 500
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()
