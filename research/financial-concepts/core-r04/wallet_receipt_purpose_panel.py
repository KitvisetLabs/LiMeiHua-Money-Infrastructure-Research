"""Explicit local synthetic review purpose; not consent or real identity."""
from wallet_receipt_scoped_window import scoped_window_panel
from wallet_receipt_versioned_panel import render_versioned_status
_SCOPE=("fixture-local-research","fixture-local-reviewer","fixture-offline-endpoint")
def purpose_panel(r,history,n,*,purpose_scope=None,locale=None,**kwargs):
    if type(purpose_scope) is not tuple or len(purpose_scope)!=3 or any(type(x) is not str for x in purpose_scope) or purpose_scope!=_SCOPE:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False
        return out
    return scoped_window_panel(r,history,n,locale=locale,**kwargs)
