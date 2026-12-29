"""Exact synthetic observation reference checked separately; no replay/freshness authority."""
from wallet_receipt_v2_paired_public import paired_public,MESSAGES
REF=b'["lmh-v2-local-observation",2,"fixture-review-v2",4,19,1,"fixture-content-v2"]'
def observed_public(path,*,observation_bytes=None,content_bytes=None,locale=None):
    if type(observation_bytes) is bytes and observation_bytes==REF:
        out=paired_public(path,content_bytes=content_bytes,locale=locale)
    else:
        out=paired_public(None,locale=locale)
        if observation_bytes is not None:
            out["category"]="hold";out["message"]=MESSAGES[out["locale"]]["hold"]
    out["fresh_generation_verified"]=False
    return out
