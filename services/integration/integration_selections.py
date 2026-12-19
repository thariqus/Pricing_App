from flask import request, jsonify
from configration.integration_config import INTEGRATIONS
from repository.integration.get_integration_sites import get_site_codes
from services.integration.clear_ho_cache import clear_ho_cache
from repository.integration.integration_selections import (
    get_integration_selections_data,
    save_integration_selections_data,
)


def get_integration_selections():
    return get_integration_selections_data()


def get_integration_enabled_sites():
    """For the HO bench: which sites may receive `integration`.

    configured=False means nothing was ever saved for it (caller keeps its legacy behaviour).
    """
    integration = request.args.get("integration", "")
    if integration not in INTEGRATIONS:
        return jsonify({"status": "error", "message": "Unknown integration"}), 400

    body, status = get_integration_selections_data()
    if status != 200:
        return body, status
    selections = body.get_json()["selections"]
    return jsonify({
        "status": "success",
        "configured": integration in selections,
        "sites": selections.get(integration, []),
    }), 200


def save_integration_selections():
    payload = request.get_json(silent=True) or {}
    selections = payload.get("selections")
    if not isinstance(selections, dict):
        return jsonify({"status": "error", "message": "selections must be an object"}), 400

    clean = {}
    for integration, sites in selections.items():
        if integration not in INTEGRATIONS:
            return jsonify({"status": "error", "message": f"Unknown integration: {integration}"}), 400
        if not isinstance(sites, list):
            return jsonify({"status": "error", "message": f"{integration}: sites must be a list"}), 400
        clean[integration] = {str(s).strip() for s in sites}

    all_sites, error = get_site_codes()
    if error:
        return jsonify({"status": "error", "message": "Unable to load sites"}), 503

    body, status = save_integration_selections_data(clean, all_sites)
    if status == 200:
        clear_ho_cache()  # make HO pick up the new selections right away
    return body, status
