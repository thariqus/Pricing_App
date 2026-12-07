"""Request-argument parsing for the HO Dashboard endpoints."""
import json
from datetime import date


class DashboardBadRequest(Exception):
    """Invalid request argument -> HTTP 400 with the message."""


def parse_date_arg(args, name):
    raw = args.get(name)
    if not raw:
        raise DashboardBadRequest(f"{name} is required (YYYY-MM-DD)")
    try:
        return date.fromisoformat(raw)
    except ValueError:
        raise DashboardBadRequest(f"{name} must be in YYYY-MM-DD format")


def parse_list_arg(args, name):
    """Filter lists are JSON arrays (customer / item names contain commas).
    Missing or empty -> None, meaning 'no filter'."""
    raw = args.get(name)
    if not raw:
        return None
    try:
        value = json.loads(raw)
    except ValueError:
        raise DashboardBadRequest(f"{name} must be a JSON array of strings")
    if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
        raise DashboardBadRequest(f"{name} must be a JSON array of strings")
    return value or None


def build_dashboard_filters(args, with_dates=True):
    filters = {
        "customers": parse_list_arg(args, "customers"),
        "items": parse_list_arg(args, "items"),
        "sites": parse_list_arg(args, "sites"),
        "channels": parse_list_arg(args, "channels"),
        "drivers": parse_list_arg(args, "drivers"),
        "cashiers": parse_list_arg(args, "cashiers"),
    }
    if with_dates:
        filters["start"] = parse_date_arg(args, "start")
        filters["end"] = parse_date_arg(args, "end")
        if filters["start"] > filters["end"]:
            raise DashboardBadRequest("start must not be after end")
    return filters
