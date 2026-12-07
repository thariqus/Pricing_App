from flask import request

from repository.ho_dashboard.get_dashboard_filters import (
    get_dashboard_available_dates_data,
    get_dashboard_customers_data,
    get_dashboard_items_data,
    get_dashboard_sites_data,
    get_dashboard_channels_data,
    get_dashboard_drivers_data,
    get_dashboard_cashiers_data,
)
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_available_dates():
    return cached("dates", {}, get_dashboard_available_dates_data)


@dashboard_endpoint
def get_dashboard_customers():
    filters = build_dashboard_filters(request.args)
    return cached("customers", filters, lambda: get_dashboard_customers_data(filters))


@dashboard_endpoint
def get_dashboard_items():
    filters = build_dashboard_filters(request.args)
    return cached("items", filters, lambda: get_dashboard_items_data(filters))


@dashboard_endpoint
def get_dashboard_sites():
    filters = build_dashboard_filters(request.args)
    return cached("sites", filters, lambda: get_dashboard_sites_data(filters))


@dashboard_endpoint
def get_dashboard_channels():
    filters = build_dashboard_filters(request.args)
    return cached("channels", filters, lambda: get_dashboard_channels_data(filters))


@dashboard_endpoint
def get_dashboard_drivers():
    filters = {**build_dashboard_filters(request.args), "drivers": None}  # the list is not narrowed by its own selection
    return cached("drivers", filters, lambda: get_dashboard_drivers_data(filters))


@dashboard_endpoint
def get_dashboard_cashiers():
    filters = {**build_dashboard_filters(request.args), "cashiers": None}  # the list is not narrowed by its own selection
    return cached("cashiers", filters, lambda: get_dashboard_cashiers_data(filters))
