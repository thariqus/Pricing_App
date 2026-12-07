"""Time buckets shared by the HO Dashboard trend charts."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from configration.ho_dashboard_config import DASHBOARD_CONFIG
from utils.ho_dashboard_filters import DashboardBadRequest


def parse_granularity(args):
    granularity = args.get("granularity", "day")
    if granularity not in ("day", "hour"):
        raise DashboardBadRequest("granularity must be 'day' or 'hour'")
    return granularity


def local_now():
    return datetime.now(ZoneInfo(DASHBOARD_CONFIG["timezone"]))


def cache_extra(end):
    """A range reaching today must never serve a stale hour -> 5-minute bucket in the cache key."""
    now = local_now()
    return (now.date(), now.hour, now.minute // 5) if end >= now.date() else None


def build_buckets(start, end, granularity):
    """Every date in range (day) or 24 hours per date (hour); today stops at the current hour,
    future dates get no hourly buckets. Keys match the SQL bucket expressions."""
    now = local_now()
    buckets = []
    day = start
    while day <= end:
        if granularity == "day":
            buckets.append(day.isoformat())
        elif day <= now.date():
            last_hour = now.hour if day == now.date() else 23
            buckets += [f"{day.isoformat()} {h:02d}:00" for h in range(last_hour + 1)]
        day += timedelta(days=1)
    return buckets
