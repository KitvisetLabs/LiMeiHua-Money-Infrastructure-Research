"""Version-separated synthetic receipt sequence, no version2 live/current review."""
from wallet_receipt_sequence_content import sequence_content_panel
from wallet_receipt_versioned_panel import render_versioned_status
_V1=b'["lmh-receipt-sequence",1,[[1,"fixture-event",3,18],[2,"fixture-event",3,18]]]'
_V2=b'["lmh-receipt-sequence",2,[[1,"fixture-event",4,19],[2,"fixture-event",4,19]]]'
def sequence_version_panel(r,history,n,*,sequence_version=None,sequence_bytes=None,locale=None,**kwargs):
    if type(sequence_version) is int and sequence_version==1 and type(sequence_bytes) is bytes and sequence_bytes==_V1:
        return sequence_content_panel(r,history,n,sequence_bytes=sequence_bytes,locale=locale,**kwargs)
    if sequence_bytes is None or (type(sequence_version) is int and sequence_version==2 and type(sequence_bytes) is bytes and sequence_bytes==_V2):
        out=render_versioned_status(None,locale)
    else:
        out=render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    out["simultaneous_state_verified"]=False;out["fresh_generation_verified"]=False
    return out
