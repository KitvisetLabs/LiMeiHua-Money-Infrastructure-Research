"""Local synthetic receipt classification with minimal neutral presentation."""
from wallet_receipt_fixture import receipt_state
from locale_catalog import resolve_locale
_LABELS={"en":{"invalid":"Review fixture input.","unsupported":"Fixture-only review.","scope-mismatch":"Review fixture scope.","duplicate-observation":"Fixture observation already listed.","unverified":"Independent fixture evidence missing.","pending-review":"Fixture observation pending review.","fixture-receipt-observed":"Synthetic receipt observation only."},
"th":{"invalid":"ตรวจสอบข้อมูลทดสอบ","unsupported":"ตรวจสอบได้เฉพาะข้อมูลทดสอบ","scope-mismatch":"ตรวจสอบขอบเขตข้อมูลทดสอบ","duplicate-observation":"มีรายการสังเกตข้อมูลทดสอบแล้ว","unverified":"ยังไม่มีหลักฐานทดสอบอิสระ","pending-review":"รอตรวจสอบหลักฐานทดสอบ","fixture-receipt-observed":"พบเพียงหลักฐานการรับแบบทดสอบ"}}
def receipt_panel(receipt,wallet,asset,seen,*,expected_context="fixture-context",locale=None):
    lang,fallback=resolve_locale(locale)
    state=receipt_state(receipt,wallet,asset,seen,expected_context)
    return {"state":state,"locale":lang,"fallback":fallback,"message":_LABELS[lang][state],
            "real_transfer":False,"identity_verified":False,"credit_authorized":False,"retry_authorized":False}
