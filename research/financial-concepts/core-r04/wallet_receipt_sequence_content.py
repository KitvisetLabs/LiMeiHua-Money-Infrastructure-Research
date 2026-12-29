"""Independent exact synthetic sequence content, not authenticated receipt history."""
from wallet_receipt_ordered_sequence import ordered_receipt_panel
from wallet_receipt_versioned_panel import render_versioned_status
_EXPECTED=b'["lmh-receipt-sequence",1,[[1,"fixture-event",3,18],[2,"fixture-event",3,18]]]'
def sequence_content_panel(r,history,n,*,sequence_bytes=None,locale=None,**kwargs):
    if sequence_bytes is None:
        out=render_versioned_status(None,locale)
    elif type(sequence_bytes) is not bytes or sequence_bytes!=_EXPECTED:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    else:
        return ordered_receipt_panel(r,history,n,locale=locale,**kwargs)
    out["simultaneous_state_verified"]=False;out["fresh_generation_verified"]=False
    return out
