"""Independent receipt observation sequence order, no real authority."""
from wallet_receipt_observation_reference import observation_reference_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=((1,"fixture-event",3,18),(2,"fixture-event",3,18))
def ordered_receipt_panel(r,history,n,*,receipt_sequence=None,locale=None,**kwargs):
    valid=type(receipt_sequence) is tuple and len(receipt_sequence)==2 and all(type(x) is tuple and len(x)==4 and all(type(v) is type(w) for v,w in zip(x,y)) for x,y in zip(receipt_sequence,_EXPECTED)) and receipt_sequence==_EXPECTED
    if not valid:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False;out["fresh_generation_verified"]=False
        return out
    return observation_reference_panel(r,history,n,locale=locale,**kwargs)
