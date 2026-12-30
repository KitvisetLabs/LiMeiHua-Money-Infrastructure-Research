"""Explicitly retrospective local-only request; live/current authority unavailable."""
from wallet_receipt_v2_retrospective_public import retrospective_public
from wallet_receipt_v2_paired_public import paired_public,MESSAGES
SCOPE=b'["lmh-v2-presentation-request",2,"previous-local-samples-only"]'
def retrospective_request(first,second,*,presentation_bytes=None,locale=None,**kwargs):
    if type(presentation_bytes) is bytes and presentation_bytes==SCOPE:
        return retrospective_public(first,second,locale=locale,**kwargs)
    out=paired_public(None,locale=locale)
    if presentation_bytes is not None:
        out["category"]="hold";out["message"]=MESSAGES[out["locale"]]["hold"]
    out["current_state_verified"]=False
    return out
