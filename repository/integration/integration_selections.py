import os
import pymysql
from flask import jsonify
from repository.mysql_connection import get_db_connection
from repository.query import (
    create_integration_site_config_table,
    select_integration_site_config,
    delete_integration_site_config,
    insert_integration_site_config,
)
from utils.log_error import logger

PRICE_DB = os.getenv("DB_P_NAME")


def _error(exc_message, log_message):
    logger.exception(log_message)
    return jsonify({"status": "error", "message": exc_message}), 500


def get_integration_selections_data():
    """{"selections": {integration: [enabled site codes]}} — only integrations that have been saved."""
    con = None
    cursor = None
    try:
        con = get_db_connection(PRICE_DB)
        cursor = con.cursor()
        cursor.execute(create_integration_site_config_table())
        cursor.execute(select_integration_site_config())
        selections = {}
        for row in cursor.fetchall():
            selections.setdefault(row["integration"], [])
            if row["enabled"]:
                selections[row["integration"]].append(row["site_code"])
        return jsonify({"status": "success", "selections": selections}), 200
    except ConnectionError:
        logger.exception("Database connection error while fetching integration selections")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except pymysql.MySQLError:
        return _error("Database error", "Database error while fetching integration selections")
    except Exception:
        return _error("Something went wrong", "Unexpected error while fetching integration selections")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()


def save_integration_selections_data(selections, all_sites):
    """Replace the saved rows of each integration: one row per site, enabled or not."""
    con = None
    cursor = None
    try:
        con = get_db_connection(PRICE_DB)
        cursor = con.cursor()
        cursor.execute(create_integration_site_config_table())
        for integration, enabled_sites in selections.items():
            cursor.execute(delete_integration_site_config(), (integration,))
            for site in all_sites:
                cursor.execute(
                    insert_integration_site_config(),
                    (integration, site, 1 if site in enabled_sites else 0),
                )
        con.commit()
        return jsonify({"status": "success", "message": "Integration configuration saved"}), 200
    except ConnectionError:
        logger.exception("Database connection error while saving integration selections")
        return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
    except pymysql.MySQLError:
        if con:
            con.rollback()
        return _error("Database error", "Database error while saving integration selections")
    except Exception:
        if con:
            con.rollback()
        return _error("Something went wrong", "Unexpected error while saving integration selections")
    finally:
        if cursor:
            cursor.close()
        if con:
            con.close()
