from datetime import date, datetime
from decimal import Decimal
from re import split


def split_filter_values(value):
    """'A|B|C' (or a list) -> ['A', 'B', 'C']"""
    if value is None:
        return []
    values = value if isinstance(value, (list, tuple)) else (str(value).split("|"))
    return [str(v).strip() for v in values if str(v).strip()]


def build_collection_filters(args):
    return {
        "from_date": args.get("from_date") or None,
        "to_date": args.get("to_date") or None,
        "sites": split_filter_values(args.get("site")),
        "customers": split_filter_values(args.get("customer")),
        "sales_orders": split_filter_values(args.get("sales_order")),
        "sales_invoices": split_filter_values(args.get("sales_invoice")),
    }


def clean_value(value):
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, Decimal):
        return float(value)
    return value


def format_rows(rows):
    return [{k: clean_value(v) for k, v in row.items()} for row in rows]


def build_driver_filters(args):
    return {
        "end_date": args.get("end_date") or None,
        "drivers": split_filter_values(args.get("driver_account")),
        "sites": split_filter_values(args.get("site")),
        "sales_orders": split_filter_values(args.get("sales_order")),
        "sales_invoices": split_filter_values(args.get("sales_invoice")),
    }


def build_sales_ho_filters(args):
    return {
        "from_date": args.get("from_date") or None,
        "to_date": args.get("to_date") or None,
        "customers": split_filter_values(args.get("customer")),
        "sites": split_filter_values(args.get("site")),
        "channels": split_filter_values(args.get("distribution_channel")),
        "sales_invoices": split_filter_values(args.get("sales_invoice")),
        "sales_orders": split_filter_values(args.get("sales_order")),
        "item_categories": split_filter_values(args.get("item_category")),
        "payment_method": args.get("payment_method") or None,
    }


def build_sales_summary_ho_filters(args):
    return {
        "from_date": args.get("from_date") or None,
        "to_date": args.get("to_date") or None,
        "sites": split_filter_values(args.get("site")),
    }


def build_customer_article_ho_filters(args):
    return {
        "sales_invoices": split_filter_values(args.get("sales_invoice")),
        "customers": split_filter_values(args.get("customer")),
        "item_codes": split_filter_values(args.get("item_code")),
        "item_names": split_filter_values(args.get("item_name")),
        "uoms": split_filter_values(args.get("uom")),
        "posting_dates": split_filter_values(args.get("posting_date")),
        "channels": split_filter_values(args.get("custom_distribution_channel")),
        "owners": split_filter_values(args.get("owner")),
        "sites": split_filter_values(args.get("site")),
    }

def build_stock_variation_filters(args):
    return {
        "warehouses": [w for w in args.getlist("warehouses") if w],
        "item_codes": [i for i in args.getlist("item_codes") if i],
        "posting_date": (args.get("posting_date") or "").strip() or None,
    }

def build_card_payment_summary_filters(args):
    return {
        "from_date": args.get("from_date") or None,
        "to_date": args.get("to_date") or None,
        "site": split_filter_values(args.get("site")),
        "customer": split_filter_values(args.get("customer")),
        "sales_invoice": split_filter_values(args.get("sales_invoice")),
        "sales_order": split_filter_values(args.get("sales_order")),
        "custom_distribution_channel": split_filter_values(
            args.get("custom_distribution_channel")
        ),
    }
