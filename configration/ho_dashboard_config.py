"""HO Dashboard site / currency configuration.

To add a site: add an entry to SITES (and CURRENCIES if the currency is new),
then set SITE in .env. An unknown site or currency stops startup with a clear message.
Amounts are never formatted here - the frontend formats with the currency served by /config.
"""
import os

SITES = {
    "UAE": {"currency": "AED", "timezone": "Asia/Dubai", "locale": "en-US"},
}

CURRENCIES = {
    "AED": {"label": "AED", "decimals": 2},
}


def load_dashboard_config() -> dict:
    site = os.getenv("SITE", "UAE")
    if site not in SITES:
        raise RuntimeError(f"Unknown SITE '{site}'. Known sites: {', '.join(SITES)}")
    site_cfg = SITES[site]
    currency = os.getenv("CURRENCY") or site_cfg["currency"]
    if currency not in CURRENCIES:
        raise RuntimeError(f"Unknown CURRENCY '{currency}'. Known currencies: {', '.join(CURRENCIES)}")
    return {
        "site": site,
        "currency": {"code": currency, **CURRENCIES[currency]},
        "timezone": site_cfg["timezone"],
        "locale": site_cfg["locale"],
    }


DASHBOARD_CONFIG = load_dashboard_config()
