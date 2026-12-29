"""Explicit local named-file scope, neither identity nor independent provenance."""
from pathlib import Path
from wallet_receipt_v2_two_capture import two_capture_public
from wallet_receipt_v2_paired_public import MESSAGES,paired_public
SCOPE=b'["lmh-v2-capture-scope",2,"distinct-local-files"]'
def distinct_capture_public(first,second,*,scope_bytes=None,previous=None,current=None,content_bytes=None,locale=None):
    out=paired_public(None,locale=locale)
    if scope_bytes is None:return out
    if type(scope_bytes) is not bytes or scope_bytes!=SCOPE:
        out["category"]="hold";out["message"]=MESSAGES[out["locale"]]["hold"];return out
    try:same=Path(first).samefile(Path(second))
    except (OSError,TypeError,ValueError):return out
    if same:
        out["category"]="hold";out["message"]=MESSAGES[out["locale"]]["hold"];return out
    return two_capture_public(first,second,previous=previous,current=current,content_bytes=content_bytes,locale=locale)
