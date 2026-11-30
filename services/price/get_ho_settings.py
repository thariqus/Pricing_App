from flask import request
from utils.log_response import _respond
from data.error_codes import INITIATING_FUNCTION, SUCCESS
from data.response import marshal_response_msg
from repository.price.get_ho_settings_data import get_ho_settings_data

SOURCE = "/api/fetch_ho_settings"

def response_log(custom_message, code, error, response_message=None):
    return _respond(
        body={},
        custom_message=custom_message,
        ipaddress=request.remote_addr,
        response_message=response_message,
        source="service",
        log_type="Get all ho settings data",
        message_code=f"PP{code}",
        log_status=code,
        error=error
    )

def get_ho_settings():
    response_log("Entered in fetch all ho settings data function", INITIATING_FUNCTION, False)
    data, error = get_ho_settings_data()
    if error['error']:
        return marshal_response_msg({
            "error_message" : "No data founded, there is no settings is added",
            "error_details" : "Something went wrong, can't select settings datas",
            "error_code" : error['error_code'],
            "is_error" : True
        })
    response_log("Fetch all ho settings data function completed", SUCCESS, False)
    return marshal_response_msg({
        "data" : data,
        "success_message" : "Successfully selected ho settings data",
        "success_code" : error['error_code'],
        "source" : SOURCE,
        "is_error" : False
    })