"""Neutral local-only V2 public presentation, no evidence identifiers."""
from locale_catalog import resolve_locale
from wallet_receipt_v2_paired_content import paired_content
MESSAGES={"en":{"local-only":"Local synthetic match only. No authority.","hold":"Review conditions before continuing.","unavailable":"Review status unavailable."},"th":{"local-only":"หลักฐานทดสอบตรงกันเฉพาะในเครื่อง ไม่มีการอนุมัติ","hold":"ตรวจสอบเงื่อนไขก่อนดำเนินการต่อ","unavailable":"ไม่สามารถแสดงสถานะการตรวจสอบได้"}}
def paired_public(path,*,content_bytes=None,locale=None):
    result=paired_content(path,content_bytes=content_bytes)
    category={"local-paired-content-match":"local-only","hold":"hold"}.get(result["category"],"unavailable")
    lang,fallback=resolve_locale(locale)
    return {"category":category,"locale":lang,"fallback":fallback,"message":MESSAGES[lang][category],"real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False,"simultaneous_state_verified":False,"fresh_generation_verified":False,"full_stack_verified":False,"origin_independence_verified":False}
