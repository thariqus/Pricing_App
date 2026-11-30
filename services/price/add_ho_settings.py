from flask import request
from repository.price.ho_settings import ho_settings
from utils.log_response import _respond
from data.response import marshal_response_msg
from data.error_codes import INITIATING_FUNCTION, BAD_REQUEST, INTERNAL_SERVER_ERROR

SOURCE = "/api/add_ho_settings"

def response_log(custom_message, code, error, response_message=None):
    return _respond(
        body={},
        custom_message=custom_message,
        ipaddress=request.remote_addr,
        response_message=response_message,
        source="service",
        log_type="Add ho settings",
        message_code=f"PP{code}",
        log_status=code,
        error=error
    )


def add_ho_settings():
    response_log("Entered in add ho settings function", INITIATING_FUNCTION, False)
    data = request.get_json()
    if not data:
        response_log("Data is not found", BAD_REQUEST, True)
        return marshal_response_msg({
            "error_message" : "Requested Body is empty, please give a valid input",
            "error_details" : "Data is required, but not found",
            "error_code" : BAD_REQUEST,
            "is_error" : True
        })
    ho_data, ho_error = ho_settings(data)
    if ho_error['error']:
        response_log("Data not inserted", INTERNAL_SERVER_ERROR, True)
        return marshal_response_msg({
            "error_message" : "HO settings data is not inserted",
            "error_details" : "Somethink went wrong, Data is not inserted",
            "error_code" : ho_error['error_code'],
            "is_error" : True
        })
    return marshal_response_msg({
        "success_message" : ho_data,
        "success_code" : ho_error['error_code'],
        "source" : SOURCE,
        "is_error" : False
    })