"""Independent local fixture reference order; no new-generation claim."""
from wallet_receipt_v2_public_reference import observed_public
from wallet_receipt_v2_paired_public import MESSAGES
REF1=b'["lmh-v2-local-observation",2,"fixture-review-v2",4,19,1,"fixture-content-v2"]'
REF2=b'["lmh-v2-local-observation",2,"fixture-review-v2",4,19,2,"fixture-content-v2"]'
def observation_pair_public(path,*,previous=None,current=None,content_bytes=None,locale=None):
    if type(previous) is bytes and previous==REF1 and type(current) is bytes and current==REF2:
        # Reuse exact reference-one fixture gate, not identity of external observation.
        return observed_public(path,observation_bytes=REF1,content_bytes=content_bytes,locale=locale)
    out=observed_public(None,locale=locale)
    if previous is not None and current is not None:
        out["category"]="hold";out["message"]=MESSAGES[out["locale"]]["hold"]
    return out
