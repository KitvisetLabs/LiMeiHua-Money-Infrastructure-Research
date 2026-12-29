"""Repeated same-generation synthetic observations are not fresh generation."""
from wallet_receipt_receipt_phase import receipt_phase_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=((1,3,18,"fixture-observed"),(2,3,18,"fixture-observed"))
def repeated_phase_panel(r,history,n,*,observations=None,review_kind=None,locale=None,**kwargs):
    valid=type(observations) is tuple and len(observations)==2 and all(type(row) is tuple and len(row)==4 and all(type(x) is type(y) for x,y in zip(row,ref)) for row,ref in zip(observations,_EXPECTED)) and observations==_EXPECTED
    if not valid or type(review_kind) is not str or review_kind!="synthetic-repeated-review":
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False
    else:
        out=receipt_phase_panel(r,history,n,locale=locale,**kwargs)
        if out["category"]=="review":
            out["message"]={"en":"Repeated synthetic generation only. New generation unavailable. No authority.","th":"หลักฐานรุ่นทดสอบซ้ำเท่านั้น ไม่ทราบรุ่นใหม่ ไม่มีการอนุมัติ"}[out["locale"]]
    out["fresh_generation_verified"]=False
    return out
