"""Separate independent synthetic receipt generation evidence."""
from wallet_receipt_fixture import Receipt
from wallet_receipt_receiver_purpose import receiver_purpose_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=("fixture-wallet","fixture-event","fixture-context",3,18)
def receipt_generation_panel(r,history,n,*,receipt_generation=None,locale=None,**kwargs):
    exact=type(receipt_generation) is tuple and len(receipt_generation)==5 and all(type(x) is type(y) for x,y in zip(receipt_generation,_EXPECTED)) and receipt_generation==_EXPECTED
    if not exact or type(r) is not Receipt or (r.wallet,r.event,r.context)!=_EXPECTED[:3]:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False
        return out
    return receiver_purpose_panel(r,history,n,locale=locale,**kwargs)
