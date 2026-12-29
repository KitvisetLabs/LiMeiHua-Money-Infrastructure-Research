"""Neutral local synthetic versioned receipt privacy status; no raw input export."""
from wallet_receipt_versioned_commitments import versioned_review
from locale_catalog import resolve_locale
_KEYS={"state","real_transfer","credit_authorized","identity_verified","retry_authorized"}
_REVIEW="fixture-versioned-commitment-review-only"
_HOLDS={"invalid","unsupported","scope-mismatch","duplicate-observation","unverified","pending-review","event-scope-conflict","history-conflict","chronology-hold","chronology-gap","history-coverage-hold","history-coverage-conflict","digest-mismatch","candidate-commitment-mismatch","commitment-domain-review","freshness-hold"}
_MESSAGES={"en":{"review":"Synthetic evidence review only. No authority.","hold":"Review conditions before continuing.","unavailable":"Review status unavailable."},
"th":{"review":"ตรวจสอบหลักฐานทดสอบเท่านั้น ไม่มีการอนุมัติ","hold":"ตรวจสอบเงื่อนไขก่อนดำเนินการต่อ","unavailable":"ไม่สามารถแสดงสถานะการตรวจสอบได้"}}
def render_versioned_status(result,locale=None):
    lang,fallback=resolve_locale(locale);category="unavailable"
    if type(result) is dict and set(result)==_KEYS and all(result[k] is False for k in (_KEYS-{"state"})) and type(result["state"]) is str:
        if result["state"]==_REVIEW:category="review"
        elif result["state"] in _HOLDS:category="hold"
    return {"category":category,"locale":lang,"fallback":fallback,"message":_MESSAGES[lang][category],"real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False}
def versioned_panel(r,history,n,*,coverage,domain,version,locale=None):
    return render_versioned_status(versioned_review(r,history,n,coverage=coverage,domain=domain,version=version),locale)
