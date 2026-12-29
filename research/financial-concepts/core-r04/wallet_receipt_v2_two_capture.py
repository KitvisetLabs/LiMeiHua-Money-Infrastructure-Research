"""Two local evidence captures, not proof of external or independent observations."""
from wallet_receipt_v2_public_observation_pair import observation_pair_public,REF1,REF2
from wallet_receipt_v2_paired_public import paired_public,MESSAGES
def two_capture_public(first_path,second_path,*,previous=None,current=None,content_bytes=None,locale=None):
    if type(previous) is not bytes or previous!=REF1 or type(current) is not bytes or current!=REF2:
        return observation_pair_public(None,previous=previous,current=current,content_bytes=content_bytes,locale=locale)
    one=paired_public(first_path,content_bytes=content_bytes,locale=locale)
    two=paired_public(second_path,content_bytes=content_bytes,locale=locale)
    category="hold" if "hold" in (one["category"],two["category"]) else ("local-only" if one["category"]==two["category"]=="local-only" else "unavailable")
    one["category"]=category;one["message"]=MESSAGES[one["locale"]][category]
    return one
