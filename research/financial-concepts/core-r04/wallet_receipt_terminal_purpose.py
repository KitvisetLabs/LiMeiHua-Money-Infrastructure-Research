"""Exact fixture clock commitment and independently declared terminal tick."""
import hashlib,hmac
from wallet_receipt_purpose_window import purpose_window_panel
from wallet_receipt_versioned_panel import render_versioned_status
_CLOCK_PIN="53141df24792d2ecf1c6a578d182948cbcb6888f25267fe1623506721f345857"
_EXPECTED_TICK=18
def terminal_purpose_panel(r,history,n,*,review_tick=None,clock_bytes=None,locale=None,**kwargs):
    if type(review_tick) is not int or review_tick!=_EXPECTED_TICK or type(clock_bytes) is not bytes or len(clock_bytes)>1024 or not hmac.compare_digest(hashlib.sha256(clock_bytes).hexdigest(),_CLOCK_PIN):
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False
        return out
    return purpose_window_panel(r,history,n,review_tick=review_tick,clock_bytes=clock_bytes,locale=locale,**kwargs)
