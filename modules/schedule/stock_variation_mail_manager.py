"""
Stock Variation Mail Manager - HARDCODED TEST VERSION.
Gateway API key/secret, subject etc. are hardcoded in the block marked
"HARDCODED TEST VALUES" below; no .env mail settings are needed (the DB
settings in Pricing_App/.env are still used). Edit that block to change them.
Recipients come from the report_mail_receivers table (pricing database).

Sends the full report as a CSV file (opens in Excel). The mail body is only a
short summary. The CSV is POSTed to the digitrack gateway (send_email_v2) as
attachments=[{"filename": ..., "content": <base64>}] together with
{to, subject, body, sender}. The gateway queues the mail; it is delivered on
its next flush_pending_emails run.

Run:
    cd /home/developer5/price_App/Pricing_App
    venv/bin/python modules/schedule/stock_variation_mail_manager.py --date 2026-12-10

    --dry-run   save the CSV and preview HTML next to this script, do not send
    --date      posting date YYYY-MM-DD (default: today - HARDCODED_DAYS_BACK)
    --to        comma separated recipients (default: report_mail_receivers table)

"""

import argparse
import base64
import csv
import io
import os
import sys
from datetime import date, datetime, timedelta
from decimal import Decimal
from html import escape

import requests
import urllib3

PRICING_APP_DIR = os.getenv("PRICING_APP_DIR", "/home/developer5/price_App/Pricing_App")
sys.path.insert(0, PRICING_APP_DIR)
os.chdir(PRICING_APP_DIR)  # so .env / relative paths of the app resolve

from dotenv import load_dotenv  # noqa: E402

load_dotenv(os.path.join(PRICING_APP_DIR, ".env"))

from repository.ho_reports.get_report_mail_receivers import get_report_mail_receivers  # noqa: E402
from repository.query import select_stock_variation_report  # noqa: E402
from repository.warehouse_connection import get_connection, pool  # noqa: E402
from utils.timezone import BUSINESS_TZ  # noqa: E402

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ===================== HARDCODED TEST VALUES (CHANGE HERE) =====================
HARDCODED_GATEWAY_URL = "https://172.16.51.122/api/method/jh_digitrack.api.email_gateway.send_email_v2"
HARDCODED_SENDER      = "admin@gmail.com"
# Frappe API key/secret of a user holding the "JH Email Integration" role
HARDCODED_API_KEY     = "fa1144c900473bb"
HARDCODED_API_SECRET  = "3cbf795ec31e8b6"
HARDCODED_SUBJECT     = "Stock Variation Report - SAP vs ERPNext"
HARDCODED_DAYS_BACK   = 1                          # 1 = yesterday, 0 = today
# ================================================================================

_EMAIL_GATEWAY_URL = HARDCODED_GATEWAY_URL
_EMAIL_SENDER = HARDCODED_SENDER
_SUBJECT = HARDCODED_SUBJECT

COLUMNS = [
    ("postingdate", "Posting Date"),
    ("plant", "Plant"),
    ("itemcode", "Item Code"),
    ("itemname", "Item Name"),
    ("uom", "UOM"),
    ("closeqty", "SAP Close Qty"),
    ("qty_after_transaction", "Qty After Txn"),
    ("difference", "Difference"),
]


# ---------------------------------------------------------------------------- data
def fetch_rows(posting_date):
    sql, params = select_stock_variation_report({"posting_date": posting_date})
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
    for r in rows:
        r["postingdate"] = posting_date  # not returned by the query
        r["difference"] = float(r["closeqty"] or 0) - float(r["qty_after_transaction"] or 0)
    rows.sort(key=lambda r: abs(r["difference"]), reverse=True)
    return rows


def _cell(v):
    if v is None:
        return ""
    if isinstance(v, (float, Decimal)):
        return round(float(v), 3)  # plain number, so Excel can sum / filter it
    return str(v)


def build_csv(rows):
    """All rows as CSV bytes. utf-8-sig so Excel reads non-English item names."""
    out = io.StringIO()
    writer = csv.writer(out)
    writer.writerow([label for _, label in COLUMNS])
    for r in rows:
        writer.writerow([_cell(r.get(k)) for k, _ in COLUMNS])
    return out.getvalue().encode("utf-8-sig")


# ---------------------------------------------------------------------------- body
def build_body(rows, posting_date, filename):
    generated = datetime.now(BUSINESS_TZ).strftime("%Y-%m-%d %H:%M")
    if rows:
        plants = len({r["plant"] for r in rows})
        summary = (f"{len(rows)} item/plant combinations differ between SAP close qty "
                   f"and ERPNext stock, across {plants} plant(s). "
                   f"The full data is in the attached file <b>{escape(filename)}</b>.")
    else:
        summary = "No stock differences found."

    return f"""<p>Stock Variation Report &mdash; posting date <b>{posting_date}</b></p>
<p>{summary}</p>
<p style="font-size:11px;color:#888">This is an auto-generated email &mdash; please do not reply.<br>
<b>Jaleel Holdings</b> | Generated on {generated}</p>"""


# ---------------------------------------------------------------------------- send
def send_email_api(body, subject, recipients, attachments=None):
    """POST to the digitrack gateway send_email_v2."""
    if not HARDCODED_API_KEY or not HARDCODED_API_SECRET:
        return {"status_code": 400, "message": "HARDCODED_API_KEY / HARDCODED_API_SECRET is empty",
                "data": None}
    if not recipients:
        return {"status_code": 400, "message": "No recipients (report_mail_receivers / --to)", "data": None}
    payload = {"to": recipients, "subject": subject, "body": body, "sender": _EMAIL_SENDER}
    if attachments:
        payload["attachments"] = [
            {"filename": name, "content": base64.b64encode(data).decode("ascii")}
            for name, data in attachments
        ]
    try:
        resp = requests.post(
            _EMAIL_GATEWAY_URL,
            json=payload,
            headers={"Authorization": f"token {HARDCODED_API_KEY}:{HARDCODED_API_SECRET}"},
            verify=False,   # self-signed cert, as in jhmail_manager.py
            timeout=30,
        )
        # Frappe wraps the return value in "message"; a rejected request can still be HTTP 200
        try:
            result = resp.json().get("message")
        except ValueError:
            result = None
        ok = (resp.status_code == 200 and isinstance(result, dict)
              and result.get("status") == "success")
        if ok and result.get("attachments") != len(attachments or []):
            ok = False
        return {
            "status_code": resp.status_code if ok or resp.status_code != 200 else 502,
            "message": "Email queued by gateway." if ok
                       else f"Gateway did not accept the mail (HTTP {resp.status_code}).",
            "data": resp.text[:500],
        }
    except requests.exceptions.SSLError as e:
        return {"status_code": 502, "message": f"SSL error contacting gateway: {e}", "data": None}
    except requests.exceptions.ConnectionError as e:
        return {"status_code": 502, "message": f"Cannot reach gateway: {e}", "data": None}
    except Exception as e:  # noqa: BLE001
        return {"status_code": 500, "message": f"Unexpected error sending email: {e}", "data": None}


def send_stock_variation_mail(posting_date=None, recipients=None, dry_run=False):
    if posting_date is None:
        back = HARDCODED_DAYS_BACK
        posting_date = (datetime.now(BUSINESS_TZ) - timedelta(days=back)).date()
    elif isinstance(posting_date, str):
        posting_date = date.fromisoformat(posting_date)

    recipients = recipients or ",".join(get_report_mail_receivers())
    rows = fetch_rows(posting_date)
    filename = f"stock_variation_{posting_date}.csv"
    attachments = [(filename, build_csv(rows))] if rows else []
    body = build_body(rows, posting_date, filename)

    if dry_run:
        preview = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               f"stock_variation_preview_{posting_date}.html")
        with open(preview, "w", encoding="utf-8") as f:
            f.write(body)
        for name, data in attachments:
            path = os.path.join(os.path.dirname(preview), name)
            with open(path, "wb") as f:
                f.write(data)
            print(f"[dry-run] CSV saved: {path}")
        print(f"[dry-run] {posting_date}: {len(rows)} rows -> {recipients or '(no recipients)'}")
        print(f"[dry-run] preview saved: {preview}")
        return {"status_code": 200, "message": "dry-run", "data": None}

    return send_email_api(body, _SUBJECT, recipients, attachments)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="posting date YYYY-MM-DD")
    ap.add_argument("--to", help="comma separated recipients (overrides report_mail_receivers)")
    ap.add_argument("--dry-run", action="store_true", help="build only, do not send")
    a = ap.parse_args()
    try:
        print(send_stock_variation_mail(a.date, a.to, a.dry_run))
    finally:
        pool.close()