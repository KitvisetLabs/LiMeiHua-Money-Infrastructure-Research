"""Exact current synthetic receipt phase content, not real finality or authority."""
from wallet_receipt_receipt_generation import receipt_generation_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=b'["lmh-receipt-phase-fixture",1,"fixture-wallet","fixture-event","fixture-context",3,18,"fixture-observed"]'
def receipt_phase_panel(r,history,n,*,phase_bytes=None,locale=None,**kwargs):
    if type(phase_bytes) is not bytes or phase_bytes!=_EXPECTED:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False
        return out
    return receipt_generation_panel(r,history,n,locale=locale,**kwargs)
