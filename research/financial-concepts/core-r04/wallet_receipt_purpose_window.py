"""Independent synthetic purpose window; never actual consent or authorization."""
from wallet_receipt_purpose_content import content_purpose_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED_WINDOW=("fixture-purpose-window",1,"fixture-review-a",3,14,18,"fixture-not-revoked")
def purpose_window_panel(r,history,n,*,purpose_window=None,review_tick=None,locale=None,**kwargs):
    valid=type(purpose_window) is tuple and len(purpose_window)==7 and all(type(x) is type(y) for x,y in zip(purpose_window,_EXPECTED_WINDOW)) and purpose_window==_EXPECTED_WINDOW
    if not valid or type(review_tick) is not int or not 14<=review_tick<=18:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False
        return out
    return content_purpose_panel(r,history,n,locale=locale,**kwargs)
