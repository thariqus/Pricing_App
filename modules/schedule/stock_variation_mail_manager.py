"""
Stock Variation Mail Manager - HARDCODED TEST VERSION.
Gateway password, recipients, subject etc. are hardcoded in the block marked
"HARDCODED TEST VALUES" below; no .env mail settings are needed (the DB
settings in Pricing_App/.env are still used). Edit that block to change them.

Same approach as jhmail_manager.py: builds an HTML body and POSTs it as JSON
{to, subject, body, sender, password} to the digitrack email gateway.

Run (from anywhere):
    PRICING_APP_DIR=/home/developer5/price_App/Pricing_App \
    GATEWAY_PASSWORD='********' \
    STOCK_VAR_MAIL_TO='a@x.com,b@x.com' \
    /home/developer5/price_App/Pricing_App/venv/bin/python \
        /home/developer5/Downloads/stock_variation_mail_manager.py --date 2026-12-10

    --dry-run   build the mail, print a summary, save preview HTML, do not send
    --date      posting date YYYY-MM-DD (default: today - STOCK_VAR_DAYS_BACK, 1)

Environment (all optional except GATEWAY_PASSWORD and recipients):
    PRICING_APP_DIR      path of Pricing_App (default below)
    GATEWAY_URL          default = gateway used by jhmail_manager.py
    GATEWAY_SENDER       default = admin@gmail.com
    GATEWAY_PASSWORD     gateway password (required for real send)
    STOCK_VAR_MAIL_TO    comma separated recipients (or use --to)
    STOCK_VAR_SUBJECT    default "Stock Variation Report - SAP vs ERPNext"
    STOCK_VAR_DAYS_BACK  default 1
"""

import argparse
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

from repository.query import select_stock_variation_report  # noqa: E402
from repository.warehouse_connection import get_connection, pool  # noqa: E402
from utils.timezone import BUSINESS_TZ  # noqa: E402

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ===================== HARDCODED TEST VALUES (CHANGE HERE) =====================
HARDCODED_GATEWAY_URL = "https://172.16.51.122/api/method/jh_digitrack.api.email_gateway.send_email"
HARDCODED_SENDER      = "admin@gmail.com"
HARDCODED_PASSWORD    = "g@lob!al"                 # gateway password
HARDCODED_RECIPIENTS  = "se13.jh@jaleel.com","bas2.jh@jaleel.com"     # comma separated
HARDCODED_SUBJECT     = "Stock Variation Report - SAP vs ERPNext"
HARDCODED_DAYS_BACK   = 1                          # 1 = yesterday, 0 = today
# ================================================================================

_EMAIL_GATEWAY_URL = HARDCODED_GATEWAY_URL
_EMAIL_SENDER = HARDCODED_SENDER
_SUBJECT = HARDCODED_SUBJECT
MAX_ROWS_IN_BODY = 200   # gateway takes a JSON body only (no attachments)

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
NUMERIC = {"closeqty", "qty_after_transaction", "difference"}


# ---------------------------------------------------------------------------- data
def fetch_rows(posting_date):
    sql, params = select_stock_variation_report({"posting_date": posting_date})
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            rows = cur.fetchall()
    for r in rows:
        r["difference"] = float(r["closeqty"] or 0) - float(r["qty_after_transaction"] or 0)
    rows.sort(key=lambda r: abs(r["difference"]), reverse=True)
    return rows


def _fmt(v):
    if v is None:
        return ""
    if isinstance(v, (float, Decimal)):
        return f"{float(v):,.3f}".rstrip("0").rstrip(".")
    return str(v)


# ---------------------------------------------------------------------------- body
def build_body(rows, posting_date):
    generated = datetime.now(BUSINESS_TZ).strftime("%Y-%m-%d %H:%M")
    shown = rows[:MAX_ROWS_IN_BODY]

    th = "".join(
        f'<th style="padding:8px 10px;background:#972E26;color:#fff;font-size:11px;'
        f'text-align:{"right" if k in NUMERIC else "left"}">{escape(label)}</th>'
        for k, label in COLUMNS
    )
    trs = ""
    for i, r in enumerate(shown):
        bg = "#ffffff" if i % 2 == 0 else "#f7f7f7"
        tds = "".join(
            f'<td style="padding:6px 10px;border-bottom:1px solid #eee;font-size:12px;'
            f'text-align:{"right" if k in NUMERIC else "left"}">{escape(_fmt(r.get(k)))}</td>'
            for k, _ in COLUMNS
        )
        trs += f'<tr style="background:{bg}">{tds}</tr>'

    if rows:
        plants = len({r["plant"] for r in rows})
        summary = (f"{len(rows)} item/plant combinations differ between SAP close qty "
                   f"and ERPNext stock, across {plants} plant(s).")
        note = (f"<p style='margin:0 0 10px;color:#666'>Showing top {len(shown)} of "
                f"{len(rows)} by absolute difference.</p>" if len(rows) > len(shown) else "")
        table = (f'<table style="border-collapse:collapse"><thead><tr>{th}</tr></thead>'
                 f"<tbody>{trs}</tbody></table>")
    else:
        summary, note, table = "No stock differences found.", "", ""

    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>{escape(_SUBJECT)}</title></head>
<body style="margin:0;padding:16px;background:#edf0f7;font-family:'Segoe UI',Helvetica,Arial,sans-serif;color:#222">
  <div style="background:#fff;border-radius:10px;padding:18px 20px;display:inline-block;max-width:100%">
    <h2 style="margin:0 0 4px;font-size:17px">&#128230;&nbsp;Stock Variation Report</h2>
    <p style="margin:0 0 12px;font-size:12px;color:#555">Posting date: <b>{posting_date}</b></p>
    <p style="margin:0 0 10px;font-size:13px">{summary}</p>
    {note}
    {table}
    <p style="margin:14px 0 0;font-size:11px;color:#888">
      This is an auto-generated email &mdash; please do not reply.<br>
      <b>Jaleel Holdings</b> | Generated on {generated}
    </p>
  </div>
</body></html>"""


# ---------------------------------------------------------------------------- send
def send_email_api(body, subject, recipients):
    """POST to the digitrack gateway (same contract as jhmail_manager.send_email_api)."""
    password = HARDCODED_PASSWORD
    if not password:
        return {"status_code": 400, "message": "HARDCODED_PASSWORD is empty", "data": None}
    if not recipients:
        return {"status_code": 400, "message": "No recipients (STOCK_VAR_MAIL_TO / --to)", "data": None}
    try:
        resp = requests.post(
            _EMAIL_GATEWAY_URL,
            json={"to": recipients, "subject": subject, "body": body,
                  "sender": _EMAIL_SENDER, "password": password},
            verify=False,   # self-signed cert, as in jhmail_manager.py
            timeout=30,
        )
        ok = resp.status_code == 200
        return {
            "status_code": resp.status_code,
            "message": "Email sent successfully via gateway." if ok
                       else f"Gateway returned HTTP {resp.status_code}.",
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

    recipients = recipients or HARDCODED_RECIPIENTS
    rows = fetch_rows(posting_date)
    body = build_body(rows, posting_date)

    if dry_run:
        preview = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                               f"stock_variation_preview_{posting_date}.html")
        with open(preview, "w", encoding="utf-8") as f:
            f.write(body)
        print(f"[dry-run] {posting_date}: {len(rows)} rows -> {recipients or '(no recipients)'}")
        print(f"[dry-run] preview saved: {preview}")
        return {"status_code": 200, "message": "dry-run", "data": None}

    return send_email_api(body, _SUBJECT, recipients)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", help="posting date YYYY-MM-DD")
    ap.add_argument("--to", help="comma separated recipients (overrides STOCK_VAR_MAIL_TO)")
    ap.add_argument("--dry-run", action="store_true", help="build only, do not send")
    a = ap.parse_args()
    try:
        print(send_stock_variation_mail(a.date, a.to, a.dry_run))
    finally:
        pool.close()