"""Separate local projection with content-before-generation anchor gate."""
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_anchor_content import read_content_anchor
from wallet_gte_local_generation import capture_generation
from wallet_gte_local_pair_capture import validate_pair
from wallet_gte_localized_availability import FLAGS
def project_content_anchor(pair,anchor,context):
    out=dict(status="hold",**dict.fromkeys(FLAGS,False))
    expected=receiver_context()
    if type(context) is not dict or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    a=read_content_anchor(anchor);row=capture_generation(pair)
    if a is None or type(row) is not tuple or len(row)!=4 or type(row[3]) is not int or row[3]<1 or validate_pair(row[:3],context["recipient_context_digest"])["category"]!="local-pair-capture-match":
        out["status"]="local-evidence-unavailable";return out
    out["status"]="local-observations-match" if a==row[3]==context["generation"] else "local-generation-hold"
    return out
