"""Net sales / returns / outstanding grouped by an invoice attribute (driver account, cashier).

The same cards are drawn for both, so one code path builds both summaries:
  - rows with no value are shown as their own group, so an empty filter always means all data;
  - `limit` keeps the top N by sales and folds the rest into "Others" (0 = no limit);
  - the matrix is a split of each group by channel (drivers) or by site (cashiers).
"""
from collections import defaultdict

from flask import request

from repository.ho_dashboard.get_dashboard_dimension import ZERO, get_dimension_rows, get_dimension_trend_rows
from utils.ho_dashboard_buckets import build_buckets, cache_extra, parse_granularity
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint

OTHERS = "Others"
MAX_LIMIT = 25


def _pct(part, whole):
    return round(part / whole * 100, 1) if whole else 0.0


def _limit(args, default):
    try:
        return max(0, min(int(args.get("limit", default)), MAX_LIMIT))
    except (TypeError, ValueError):
        return default


def _order(totals, none_label, limit):
    """Names by value descending; 'No x' last. Returns (kept names, folded names)."""
    real = sorted((n for n in totals if n != none_label), key=lambda n: (-totals[n], n))
    kept = real[:limit] if limit else real
    return kept, real[len(kept):]


def _fold(names, folded, none_label, has_none):
    out = list(names)
    if folded:
        out.append(OTHERS)
    if has_none:
        out.append(none_label)
    return out


def _only_named():
    return request.args.get("only_named") in ("1", "true")


def summary(kind, none_label, matrix_by, limit):
    filters = build_dashboard_filters(request.args)
    rows = cached(f"{kind}_rows", filters, lambda: get_dimension_rows(kind, filters), cache_extra(filters["end"]))

    by_name = defaultdict(lambda: dict(ZERO))
    split = defaultdict(lambda: defaultdict(float))  # name -> channel / site -> sales
    for (value, site, channel), v in rows.items():
        name = value or none_label
        for k in ZERO:
            by_name[name][k] += v[k]
        split[name][(channel if matrix_by == "channel" else site) or "-"] += v["sales"]

    if _only_named():  # drop the "No x" group; every share/total is then relative to the named groups
        by_name.pop(none_label, None)
    sales_of = {n: d["sales"] for n, d in by_name.items()}
    kept, folded = _order(sales_of, none_label, limit)
    fold_map = {n: OTHERS for n in folded}
    grouped = defaultdict(lambda: dict(ZERO))
    grouped_split = defaultdict(lambda: defaultdict(float))
    for name, d in by_name.items():
        g = fold_map.get(name, name)
        for k in ZERO:
            grouped[g][k] += d[k]
        for key, amount in split[name].items():
            grouped_split[g][key] += amount

    all_sales = sum(d["sales"] for d in by_name.values())  # = Net Sales for the same filters
    named_sales = all_sales - by_name[none_label]["sales"] if none_label in by_name else all_sales
    order = _fold(kept, folded, none_label, none_label in by_name)
    items = []
    for g in order:
        d = grouped[g]
        gross = d["sales"] + d["returned"]
        items.append(
            {
                "name": g,
                "sales": round(d["sales"], 2),
                "share": _pct(d["sales"], all_sales),
                "invoices": d["invoices"],
                "avg_invoice": round(d["sales"] / d["invoices"], 2) if d["invoices"] else 0.0,
                "returned": round(d["returned"], 2),
                "return_invoices": d["return_invoices"],
                "return_rate": _pct(d["returned"], gross),
                "outstanding": round(d["outstanding"], 2),
                "outstanding_rate": _pct(d["outstanding"], d["sales"]),
            }
        )
    keys = sorted({k for m in grouped_split.values() for k in m})
    matrix = [{"name": g, "by": {k: round(grouped_split[g].get(k, 0.0), 2) for k in keys}, "total": round(grouped[g]["sales"], 2)} for g in order]
    total = lambda k: sum(d[k] for d in by_name.values())
    outstanding = total("outstanding")
    top_out = max(items, key=lambda i: i["outstanding"], default=None)
    return {
        "items": items,
        "matrix": matrix,
        "keys": keys,
        "totals": {
            "count": len([n for n in by_name if n != none_label]),  # real groups, before folding
            "sales": round(all_sales, 2),
            "named_sales": round(named_sales, 2),
            "unnamed_sales": round(all_sales - named_sales, 2),
            "named_share": _pct(named_sales, all_sales),
            "invoices": total("invoices"),
            "returned": round(total("returned"), 2),
            "return_invoices": total("return_invoices"),
            "outstanding": round(outstanding, 2),
            "outstanding_rate": _pct(outstanding, all_sales),
            "top_share": items[0]["share"] if items else 0.0,
            "top_outstanding": top_out["name"] if top_out and top_out["outstanding"] > 0 else None,
            "top_outstanding_share": _pct(top_out["outstanding"], outstanding) if top_out and outstanding > 0 else 0.0,
        },
    }


def trend(kind, none_label, limit):
    filters = build_dashboard_filters(request.args)
    granularity = parse_granularity(request.args)
    rows = cached(
        f"{kind}_trend",
        {**filters, "g": granularity},
        lambda: get_dimension_trend_rows(kind, filters, granularity),
        cache_extra(filters["end"]),
    )
    totals = defaultdict(float)
    cell = defaultdict(lambda: defaultdict(float))
    if _only_named():
        rows = [r for r in rows if r[1]]
    for bucket, value, amount in rows:
        totals[value or none_label] += amount
    kept, folded = _order(totals, none_label, limit)
    fold_map = {n: OTHERS for n in folded}
    for bucket, value, amount in rows:
        name = value or none_label
        cell[bucket][fold_map.get(name, name)] += amount
    names = _fold(kept, folded, none_label, none_label in totals)
    points = [
        {"bucket": b, "by": {n: round(cell.get(b, {}).get(n, 0.0), 2) for n in names}}
        for b in build_buckets(filters["start"], filters["end"], granularity)
    ]
    return {"granularity": granularity, "names": names, "points": points}


@dashboard_endpoint
def get_dashboard_drivers_summary():
    return summary("driver", "No driver", "channel", _limit(request.args, 0))


@dashboard_endpoint
def get_dashboard_driver_trend():
    return trend("driver", "No driver", _limit(request.args, 0))


@dashboard_endpoint
def get_dashboard_cashiers_summary():
    return summary("cashier", "No cashier", "site", _limit(request.args, 12))


@dashboard_endpoint
def get_dashboard_cashier_trend():
    return trend("cashier", "No cashier", _limit(request.args, 12))
