"""One bounded extra capture round; no promise of stable external state."""
from wallet_receipt_v2_distinct_capture import distinct_capture_public
def rechecked_capture_public(first,second,**kwargs):
    one=distinct_capture_public(first,second,**kwargs)
    if one["category"]!="local-only":return one
    return distinct_capture_public(first,second,**kwargs)
