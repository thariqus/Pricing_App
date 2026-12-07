from collections import defaultdict

from flask import request

from repository.ho_dashboard.get_dashboard_channels import (
    get_dashboard_channel_rows,
    get_dashboard_channel_trend_rows,
)
from utils.ho_dashboard_buckets import build_buckets, cache_extra, parse_granularity
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

ZERO = {"sales": 0.0, "invoices": 0, "returned": 0.0, "return_invoices": 0, "collected": 0.0, "outstanding": 0.0}


def _pct(part, whole):
    return round(part / whole * 100, 1) if whole else 0.0


@dashboard_endpoint
def get_dashboard_channels_summary():
    """Net sales, returns, collections and outstanding per distribution channel, plus a site x channel matrix."""
    filters = build_dashboard_filters(request.args)
    rows = cached("channels_summary", filters, lambda: get_dashboard_channel_rows(filters), cache_extra(filters["end"]))

    by_channel = defaultdict(lambda: dict(ZERO))
    by_site = defaultdict(lambda: defaultdict(float))
    unlinked = 0.0  # payments allocated to no invoice: they carry no channel
    for (site, channel), v in rows.items():
        if channel is None:
            unlinked += v["collected"]
            continue
        d = by_channel[channel]
        for k in ZERO:
            d[k] += v[k]
        if site:
            by_site[site][channel] += v["sales"]

    total_sales = sum(d["sales"] for d in by_channel.values())
    channels = []
    for ch, d in sorted(by_channel.items(), key=lambda kv: (-kv[1]["sales"], kv[0])):
        gross = d["sales"] + d["returned"]  # returns are netted off sales, so gross sales = net + returned
        channels.append(
            {
                "channel": ch,
                "sales": round(d["sales"], 2),
                "share": _pct(d["sales"], total_sales),
                "invoices": d["invoices"],
                "avg_invoice": round(d["sales"] / d["invoices"], 2) if d["invoices"] else 0.0,
                "returned": round(d["returned"], 2),
                "return_invoices": d["return_invoices"],
                "return_rate": _pct(d["returned"], gross),
                "collected": round(d["collected"], 2),
                "collection_rate": _pct(d["collected"], d["sales"]),
                "outstanding": round(d["outstanding"], 2),
            }
        )
    order = [c["channel"] for c in channels]
    sites = [
        {"site": s, "by_channel": {c: round(by_site[s].get(c, 0.0), 2) for c in order}, "total": round(sum(by_site[s].values()), 2)}
        for s in sorted(by_site)
    ]
    sum_ = lambda k: sum(d[k] for d in by_channel.values())
    return {
        "channels": channels,
        "sites": sites,
        "totals": {
            "channels": len(channels),
            "sales": round(total_sales, 2),
            "invoices": sum_("invoices"),
            "returned": round(sum_("returned"), 2),
            "collected": round(sum_("collected") + unlinked, 2),
            "unlinked_collected": round(unlinked, 2),
            "outstanding": round(sum_("outstanding"), 2),
            "top_share": channels[0]["share"] if channels else 0.0,
        },
    }


@dashboard_endpoint
def get_dashboard_channel_trend():
    """Net sales per day (hour for a single day) and channel."""
    filters = build_dashboard_filters(request.args)
    granularity = parse_granularity(request.args)
    rows = cached(
        "channel_trend", {**filters, "g": granularity}, lambda: get_dashboard_channel_trend_rows(filters, granularity), cache_extra(filters["end"])
    )
    totals = defaultdict(float)
    cell = defaultdict(lambda: defaultdict(float))
    for bucket, channel, amount in rows:
        if channel is None:
            continue
        totals[channel] += amount
        cell[bucket][channel] += amount
    channels = [c for c, _ in sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))]
    points = [
        {"bucket": b, "by_channel": {c: round(cell.get(b, {}).get(c, 0.0), 2) for c in channels}}
        for b in build_buckets(filters["start"], filters["end"], granularity)
    ]
    return {"granularity": granularity, "channels": channels, "points": points}
