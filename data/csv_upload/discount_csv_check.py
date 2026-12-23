from utils.date_converter import convert_datetime
from utils.backdate_validator import previous_date_checker
from utils.invalid_csv_list import reject_csv_list
from utils.priority_validator import priority_error
from repository.price.get_ho_settings_data import get_ho_settings_data


def check_discount_csv_items(records, response_message):
    invalid_item_data = []
    valid_item_data = []
    settings_data = get_ho_settings_data()[0]

    message = (response_message or {}).get("message") or {}

    missing_items = set(
        message.get("item", {}).get("item_codes") or []
    )

    missing_item_uoms = {
        (
            item.get("item_code"),
            item.get("uom")
        )
        for item in message.get("item_uoms", {}).get("item_uom", [])
        if item.get("item_code") and item.get("uom")
    }

    for data in records:

        raw = dict(data)

        if data.get("item_no") in missing_items:
            invalid_item_data = reject_csv_list(
                invalid_item_data,
                "Item Not Found",
                raw
            )
            continue

        item_uom = (
            data.get("item_no"),
            data.get("uom")
        )

        if item_uom in missing_item_uoms:
            invalid_item_data = reject_csv_list(
                invalid_item_data,
                "UOM Not Found",
                raw
            )
            continue

        # ---- date / time ----
        try:
            convert_datetime(data)          # mutates `data` only, `raw` stays original
        except ValueError as e:
            invalid_item_data = reject_csv_list(invalid_item_data, f"Invalid date: {e}", raw)
            continue

        reason = previous_date_checker(data)
        if reason:
            invalid_item_data = reject_csv_list(invalid_item_data, reason, raw)
            continue

        if not data.get("starting_date") or not data.get("ending_date"):
            invalid_item_data = reject_csv_list(invalid_item_data, "Starting Date and Ending Date are required", raw)
            continue

        # both are 'YYYY-MM-DD HH:MM:SS', so string comparison is chronological
        if data["starting_date"] > data["ending_date"]:
            invalid_item_data = reject_csv_list(invalid_item_data, "Starting Date cannot be after Ending Date", raw)
            continue

        if data["currency"] != settings_data[0]['default_currency']:
            invalid_item_data = reject_csv_list(invalid_item_data, "Invalid currency is entered", raw)
            continue

        if int(data["sales_organization_code"]) != settings_data[0]['sales_organization_code']:
            invalid_item_data = reject_csv_list(invalid_item_data, "Sales organization code is wrong", raw)
            continue

        condition_type = (data.get("condition_type") or "").strip()
        if not condition_type:
            invalid_item_data = reject_csv_list(
                invalid_item_data,
                "Condition type is missing (expected 'ZEN2')",
                raw
            )
            continue
        if condition_type != "ZEN2":
            invalid_item_data = reject_csv_list(
                invalid_item_data,
                f"Condition type '{condition_type}' is invalid (expected 'ZEN2')",
                raw
            )
            continue

        # ---- priority / key fields ----
        reason = priority_error(data)
        if reason:
            invalid_item_data = reject_csv_list(invalid_item_data, reason, raw)
            continue

        data["active"] = 1
        valid_item_data.append(data)

    return valid_item_data, invalid_item_data