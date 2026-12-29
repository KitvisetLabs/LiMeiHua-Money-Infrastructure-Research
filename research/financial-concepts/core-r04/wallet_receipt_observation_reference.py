"""Independent declared synthetic observation reference, not live verification."""
from wallet_receipt_repeated_phase import repeated_phase_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=("fixture-independent-observation","fixture-event",3,18,((1,3,18,"fixture-observed"),(2,3,18,"fixture-observed")))
def observation_reference_panel(r,history,n,*,reference=None,locale=None,**kwargs):
    if reference is None:
        out=render_versioned_status(None,locale)
        out["simultaneous_state_verified"]=False;out["fresh_generation_verified"]=False
        return out
    valid=type(reference) is tuple and len(reference)==5 and all(type(x) is type(y) for x,y in zip(reference,_EXPECTED)) and reference==_EXPECTED
    if not valid or kwargs.get("observations")!=_EXPECTED[4]:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
        out["simultaneous_state_verified"]=False;out["fresh_generation_verified"]=False
        return out
    return repeated_phase_panel(r,history,n,locale=locale,**kwargs)
