"""Synthetic recipient context binds receipt context before terminal review."""
from wallet_receipt_fixture import Receipt
from wallet_receipt_terminal_purpose import terminal_purpose_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=("fixture-local-reviewer","fixture-offline-endpoint","fixture-context",3,18)
def receiver_purpose_panel(r,history,n,*,receiver_context=None,locale=None,**kwargs):
    valid=type(receiver_context) is tuple and len(receiver_context)==5 and all(type(x) is type(y) for x,y in zip(receiver_context,_EXPECTED)) and receiver_context==_EXPECTED
    if not valid or type(r) is not Receipt or r.context!=_EXPECTED[2] or kwargs.get("review_tick")!=_EXPECTED[4]:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False
        return out
    return terminal_purpose_panel(r,history,n,locale=locale,**kwargs)
