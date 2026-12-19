import os
import requests
from utils.log_error import logger

# jaleel_ho.sap_outbound.integration_sites.clear_integration_cache
CLEAR_CACHE_PATH = "/api/method/jaleel_ho.sap_outbound.integration_sites.clear_integration_cache"


def clear_ho_cache():
    """Tell HO to drop its cached selections. Best effort: HO's cache also expires on its own,
    so a failure here must never fail the save."""
    base = os.getenv("HO_BENCH_URL")
    if not base:
        return False
    try:
        res = requests.post(f"{base.strip().strip(chr(34)).rstrip('/')}{CLEAR_CACHE_PATH}", timeout=3)
        res.raise_for_status()
        return True
    except Exception:
        logger.exception("Unable to clear HO integration cache (it will expire on its own)")
        return False
