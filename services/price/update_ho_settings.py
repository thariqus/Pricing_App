import os
from flask import request
from repository.price.update_ho_settings_data import update_ho_settings_data
from utils.log_response import _respond
from data.error_codes import INITIATING_FUNCTION, BAD_REQUEST, SUCCESS
from data.response import marshal_response_msg


SOURCE = "/api/edit_ho_settings"

def response_log(custom_message, code, error, response_message=None):
    return _respond(
        body={},
        custom_message=custom_message,
        ipaddress=request.remote_addr,
        response_message=response_message,
        source="service",
        log_type="Edit ho settings",
        message_code=f"PP{code}",
        log_status=code,
        error=error
    )

def update_ho_settings(ho_id):
    response_log("Entered in ho settings edit function", INITIATING_FUNCTION, False)
    if not ho_id:
        return marshal_response_msg({
            "error_message" : "HO settings is required, not found",
            "error_details" : "Id is required",
            "error_code" : BAD_REQUEST,
            "is_error" : True
        })
    ho_settings_data = request.get_json()
    if not ho_settings_data:
        return marshal_response_msg({
            "error_message" : "NO data provided for edit, please provide a valid data",
            "error_details" : "Request body is empty",
            "error_code" : BAD_REQUEST,
            "is_error" : True
        })
    data, error = update_ho_settings_data(ho_id, ho_settings_data)
    if error['error']:
        return marshal_response_msg({
            "error_message" : "HO settings data not edited..",
            "error_details" : "Something went wrong, Data is not edited..",
            "error_code" : error['error'],
            "is_error" : True
        })
    response_log("Ho settings edit function completed", SUCCESS, False)
    return marshal_response_msg({
        "success_message" : "HO settings edited successfully",
        "success_code" : error['error_code'],
        "source" : SOURCE,
        "is_error" : False
    }) 