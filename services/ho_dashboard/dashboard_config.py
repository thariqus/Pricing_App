from configration.ho_dashboard_config import DASHBOARD_CONFIG
from utils.ho_dashboard_response import dashboard_endpoint


@dashboard_endpoint
def get_dashboard_config():
    return DASHBOARD_CONFIG
