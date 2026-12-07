"""Shared error handling for the HO Dashboard services (same error shape as the ho_reports)."""
from functools import wraps

import psycopg
from flask import jsonify
from psycopg_pool import PoolTimeout

from utils.ho_dashboard_filters import DashboardBadRequest
from utils.log_error import logger


def dashboard_endpoint(fn):
    """Wrap a service function: success -> JSON payload, errors -> {"status": "error", "message": ...}."""

    @wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return jsonify(fn(*args, **kwargs)), 200
        except DashboardBadRequest as e:
            return jsonify({"status": "error", "message": str(e)}), 400
        except (PoolTimeout, psycopg.OperationalError):
            logger.exception("Warehouse connection error in HO dashboard (%s)", fn.__name__)
            return jsonify({"status": "error", "message": "Unable to connect to the database"}), 503
        except psycopg.Error:
            logger.exception("Database error in HO dashboard (%s)", fn.__name__)
            return jsonify({"status": "error", "message": "Database error"}), 500
        except Exception:
            logger.exception("Unexpected error in HO dashboard (%s)", fn.__name__)
            return jsonify({"status": "error", "message": "Something went wrong"}), 500

    return wrapper
