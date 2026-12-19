import os
from flask_cors import CORS
from flask import Flask, render_template, request
import requests
from services.price.create_single_price import create_single_item_price
from services.price.fetch_all_price import fetch_all_items_prices
from services.price.update_price import update_item_price
from services.price.ho_price_upload import ho_price_upload
from services.price.filter_prices import filter_items_prices
from services.price.get_priority import get_items_price_priority
from services.price.ho_to_store_csv import ho_to_store_csv
from services.price.ho_to_store_integration import ho_to_store_integration
from services.price.store_to_ho_data import store_to_ho_data
from services.price.ho_to_store_singel_price import ho_to_store_single_price
from services.price.notify_stores import notify_store
from services.price.get_logs import get_logs
from services.price.get_replication import get_replication
from services.price.add_sites import add_sites
from services.price.get_all_sites import get_all_sites
from services.price.site_delete import site_delete
from services.price.site_edit import site_edit
from services.price.site_stop import site_stop
from services.price.site_start import site_start
from services.price.get_expired_logs import get_expired_logs
from services.price.get_exp_prices import get_exp_prices
from services.price.add_ho_settings import add_ho_settings
from services.price.get_ho_settings import get_ho_settings
from services.price.update_ho_settings import update_ho_settings
from services.discount.create_single_discount import create_single_item_discount
from services.discount.ho_discount_upload import ho_discount_upload
from services.discount.notify_discount_store import notify_discount_store
from services.discount.fetch_all_discount import fetch_all_discounts
from services.discount.filter_discount import filter_items_discount
from data.csv_upload.discount_csv_upload import upload_discount_csv
from datetime import datetime, date
from flask.json.provider import DefaultJSONProvider
from services.discount.update_discount import update_item_discount
from repository.discount.update_discount import update_discount_data
from services.ho_reports.collection_report import get_collection_report
from repository.price.fetch_ho_price_records_by_version import get_prices_from_version
from repository.discount.fetch_ho_discount_records_by_version import get_discounts_from_version
from services.price.get_price_version import get_price_version
from data.csv_upload.discount_csv_upload import upload_discount_csv
from datetime import datetime, date
from flask.json.provider import DefaultJSONProvider
from repository.price.is_central_check import is_central_check

from services.ho_reports.driver_report import get_driver_report
from services.ho_reports.sales_ho_report import get_sales_ho_report
from services.ho_reports.sales_summary_ho_report import get_sales_summary_ho_report
from services.ho_reports.customer_article_ho_report import get_customer_article_ho_report
from services.ho_reports.stock_variation_report import get_stock_variation_report
from services.ho_dashboard.dashboard_config import get_dashboard_config
from services.ho_dashboard.dashboard_filters import (
    get_dashboard_available_dates,
    get_dashboard_customers,
    get_dashboard_items,
    get_dashboard_sites,
    get_dashboard_channels,
    get_dashboard_drivers,
    get_dashboard_cashiers,
)
from services.ho_dashboard.dashboard_kpis import get_dashboard_kpis
from services.ho_dashboard.dashboard_sales_trend import get_dashboard_sales_trend
from services.ho_dashboard.dashboard_collection import get_dashboard_collection_trend
from services.ho_dashboard.dashboard_returns import get_dashboard_returns
from services.ho_dashboard.dashboard_top_customers import get_dashboard_top_customers
from services.ho_dashboard.dashboard_top_items import get_dashboard_top_items
from services.ho_dashboard.dashboard_aging import get_dashboard_aging
from services.ho_dashboard.dashboard_aging_invoices import get_dashboard_aging_invoices
from services.ho_dashboard.dashboard_payment_modes import get_dashboard_payment_modes
from services.ho_dashboard.dashboard_channels import (
    get_dashboard_channels_summary,
    get_dashboard_channel_trend,
)
from services.ho_dashboard.dashboard_dimension import (
    get_dashboard_cashier_trend,
    get_dashboard_cashiers_summary,
    get_dashboard_driver_trend,
    get_dashboard_drivers_summary,
)
from services.ho_dashboard.dashboard_sales_by_hour import get_dashboard_sales_by_hour
from services.ho_dashboard.dashboard_invoice_value import get_dashboard_invoice_value
from services.ho_dashboard.dashboard_active_customers import get_dashboard_active_customers
from services.ho_reports.credit_report import get_card_payment_summary_report
from services.integration.integration_sites import get_integration_sites
from services.integration.integration_selections import (
    get_integration_selections,
    get_integration_enabled_sites,
    save_integration_selections,
)
from flask import jsonify
from utils.auth import admin_required


app = Flask(__name__)
 
class CustomJSONProvider(DefaultJSONProvider):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.strftime("%Y-%m-%d %H:%M:%S")
        if isinstance(obj, date):
            return obj.strftime("%Y-%m-%d")
        return super().default(obj)
 
 
app.json = CustomJSONProvider(app)
app.json.sort_keys = False
CORS(
    app,
    resources={
        r"/api/ho_reports/*": {"origins": os.getenv("FRONTEND_ORIGIN", "").split(",")},
        r"/api/ho_dashboard/*": {"origins": os.getenv("FRONTEND_ORIGIN", "").split(",")},
        r"/api/integration_config/*": {"origins": os.getenv("FRONTEND_ORIGIN", "").split(",")},
    },
)


# pages
@app.get("/")
def index_call():
    return render_template("index.html")

@app.get("/log_message")
# @admin_required
def log_message():
    return render_template("log_message.html")

@app.get("/api/logs")
# @admin_required
def api_logs():
    return get_logs()

@app.get("/api/expired_logs")
def expired_logs():
    return get_expired_logs()

#functions
@app.post("/api/items/create_singel_item_price")
def add_single_price():
    return create_single_item_price()

@app.route('/api/items/fetch_all_item_prices', methods=['POST'])
def main_function():
    return fetch_all_items_prices()

@app.get("/api/items/fetch_all_expired_prices")
def fetch_exp_price():
    return get_exp_prices()

@app.route('/api/items/update_item_prices/',methods=['PUT'])
def main_update_price():
    return update_item_price()

@app.route('/api/items/filter_item_prices', methods=['POST'])
def main_filter_prices():
    return filter_items_prices()

@app.route('/api/get_discounted_item_price', methods=['POST'])
def get_items_prices():
    return get_items_price_priority()

#discount functions

#discount pages

@app.get("/discount")
def discount():
    return render_template("discount.html")


@app.route('/api/items/create_single_item_discount', methods=['POST'])
def create_single_discount_view():
    return create_single_item_discount()

@app.route('/api/items/create_csv_item_discount', methods=['POST'])
def create_csv_discount():
    return ho_discount_upload()

@app.route('/api/items/fetch_all_discount_prices', methods=['POST'])
def fetch_discount():
    return fetch_all_discounts()

@app.route('/api/items/filter_discount_prices', methods=['POST'])
def filter_discount():
    return filter_items_discount()

@app.route("/api/items/update_item_discounts/", methods=["PUT"])
def update_item_discounts():
    return update_item_discount()

@app.route("/api/items/notify_discount_stores", methods=["GET"])
def notify_discount_stores_view():
    return notify_discount_store()


@app.route("/api/items/discount/version/<int:version_id>")
def discounts_from_version(version_id):
    skip = request.args.get("skip", 0, type=int)
    site_code = request.args.get("site_code", type=int)
    rows = get_discounts_from_version(version_id, site_code, skip)
    return jsonify(
        {
            "status": "success",
            "version_id": version_id,
            "count": len(rows),
            "data": rows,
        }
    ), 200


# price

@app.route("/api/items/central_app", methods=['POST'])
def central_app():
    return ho_price_upload()

#integration
@app.post("/api/items/store_csv_uploads")
def ho_store_csv_upload():
    return ho_to_store_csv()

@app.post("/api/items/store_singel_price")
def ho_to_store_price():
    return ho_to_store_single_price()

#integration pages
@app.get("/integration")
def integration():
    return render_template("integration.html")

@app.route("/api/items/integration_check")
def integration_check():
    return ho_to_store_integration()

@app.route("/api/items/get_repliaction_data/<int:version_id>/<int:site_id>")
def get_replication_data(version_id, site_id):
    return get_replication(version_id, site_id)

@app.get("/settings")
def settings():
    settings = []
    IS_CENTRAL = is_central_check()['IS_CENTRAL']
    return render_template("settings.html", settings=settings, is_central=IS_CENTRAL)

@app.get("/site-details/<siteid>")
def site_details(siteid):
    return render_template("site_detail.html", site_code=siteid)

@app.get("/api/items/site_details/<siteid>")
def site_details_api(siteid):
    return store_to_ho_data(siteid)

@app.route("/api/items/notify_stores", methods=['GET'])
def get_notification():
    return notify_store()

@app.route("/api/items/prices/version/<int:version_id>")
def prices_from_version(version_id):
    skip = request.args.get("skip", 0, type=int)
    site_code = request.args.get("site_code", type=int)
    return get_price_version(version_id, site_code, skip)

# site settings code

@app.route("/api/add_site_settings", methods=['POST'])
def add_site_settings():
    return add_sites()

@app.route("/api/get_all_sites")
def get_site_details():
    return get_all_sites()

@app.route("/api/delete_site/<int:site_id>", methods=['DELETE'])
def delete_site(site_id):
    return site_delete(site_id)

@app.route("/api/update_site/<int:site_id>", methods=['PUT'])
def edit_site(site_id):
    return site_edit(site_id)

@app.route('/api/stop_site', methods=['POST'])
def stop_site():
    return site_stop()

@app.route('/api/start_site', methods=['POST'])
def start_site():
    return site_start()

@app.post("/api/add_ho_settings")
def ho_settings():
    return add_ho_settings()

@app.get("/api/fetch_ho_settings")
def fetch_ho_settings():
    return get_ho_settings()

@app.put("/api/edit_ho_settings/<int:ho_id>")
def edit_ho_settings(ho_id):
    return update_ho_settings(ho_id)


# HO reports
@app.get("/api/ho_reports/collection_report")
def collection_report():
    return get_collection_report()


@app.get("/api/ho_reports/driver_report")
def driver_report():
    return get_driver_report()


@app.get("/api/ho_reports/sales_ho_report")
def sales_ho_report():
    return get_sales_ho_report()


@app.get("/api/ho_reports/sales_summary_ho_report")
def sales_summary_ho_report():
    return get_sales_summary_ho_report()


@app.get("/api/ho_reports/customer_article_ho_report")
def customer_article_ho_report():
    return get_customer_article_ho_report()

@app.get("/api/ho_report/stock_variation_report")
def ho_stock_variation_report():
    return get_stock_variation_report()

@app.get("/api/ho_reports/credit_ho_report")
def credit_ho_report():
    return get_card_payment_summary_report()

# Integration configuration
@app.get("/api/integration_config/sites")
def integration_config_sites():
    return get_integration_sites()

@app.get("/api/integration_config/selections")
def integration_config_selections():
    return get_integration_selections()

@app.put("/api/integration_config/selections")
def integration_config_save():
    return save_integration_selections()

@app.get("/api/integration_config/enabled_sites")
def integration_config_enabled_sites():
    return get_integration_enabled_sites()

# HO dashboard
@app.get("/api/ho_dashboard/config")
def ho_dashboard_config():
    return get_dashboard_config()


@app.get("/api/ho_dashboard/sites")
def ho_dashboard_sites():
    return get_dashboard_sites()


@app.get("/api/ho_dashboard/cashiers")
def ho_dashboard_cashiers():
    return get_dashboard_cashiers()


@app.get("/api/ho_dashboard/drivers")
def ho_dashboard_drivers():
    return get_dashboard_drivers()


@app.get("/api/ho_dashboard/channels")
def ho_dashboard_channels():
    return get_dashboard_channels()


@app.get("/api/ho_dashboard/available_dates")
def ho_dashboard_available_dates():
    return get_dashboard_available_dates()


@app.get("/api/ho_dashboard/customers")
def ho_dashboard_customers():
    return get_dashboard_customers()


@app.get("/api/ho_dashboard/items")
def ho_dashboard_items():
    return get_dashboard_items()


@app.get("/api/ho_dashboard/kpis")
def ho_dashboard_kpis():
    return get_dashboard_kpis()


@app.get("/api/ho_dashboard/sales_trend")
def ho_dashboard_sales_trend():
    return get_dashboard_sales_trend()


@app.get("/api/ho_dashboard/collection_trend")
def ho_dashboard_collection_trend():
    return get_dashboard_collection_trend()


@app.get("/api/ho_dashboard/returns")
def ho_dashboard_returns():
    return get_dashboard_returns()


@app.get("/api/ho_dashboard/top_customers")
def ho_dashboard_top_customers():
    return get_dashboard_top_customers()


@app.get("/api/ho_dashboard/top_items")
def ho_dashboard_top_items():
    return get_dashboard_top_items()


@app.get("/api/ho_dashboard/cashiers_summary")
def ho_dashboard_cashiers_summary():
    return get_dashboard_cashiers_summary()


@app.get("/api/ho_dashboard/cashier_trend")
def ho_dashboard_cashier_trend():
    return get_dashboard_cashier_trend()


@app.get("/api/ho_dashboard/drivers_summary")
def ho_dashboard_drivers_summary():
    return get_dashboard_drivers_summary()


@app.get("/api/ho_dashboard/driver_trend")
def ho_dashboard_driver_trend():
    return get_dashboard_driver_trend()


@app.get("/api/ho_dashboard/channels_summary")
def ho_dashboard_channels_summary():
    return get_dashboard_channels_summary()


@app.get("/api/ho_dashboard/channel_trend")
def ho_dashboard_channel_trend():
    return get_dashboard_channel_trend()


@app.get("/api/ho_dashboard/payment_modes")
def ho_dashboard_payment_modes():
    return get_dashboard_payment_modes()


@app.get("/api/ho_dashboard/aging")
def ho_dashboard_aging():
    return get_dashboard_aging()


@app.get("/api/ho_dashboard/aging_invoices")
def ho_dashboard_aging_invoices():
    return get_dashboard_aging_invoices()


@app.get("/api/ho_dashboard/sales_by_hour")
def ho_dashboard_sales_by_hour():
    return get_dashboard_sales_by_hour()


@app.get("/api/ho_dashboard/invoice_value")
def ho_dashboard_invoice_value():
    return get_dashboard_invoice_value()


@app.get("/api/ho_dashboard/active_customers")
def ho_dashboard_active_customers():
    return get_dashboard_active_customers()
