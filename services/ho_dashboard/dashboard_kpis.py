from flask import request

from repository.ho_dashboard.get_dashboard_kpis import get_dashboard_kpis_data
from utils.ho_dashboard_cache import cached
from utils.ho_dashboard_filters import build_dashboard_filters
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_kpis():
    filters = build_dashboard_filters(request.args)
    return cached("kpis", filters, lambda: get_dashboard_kpis_data(filters))
