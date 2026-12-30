"""Revised neutral generation labels, offline toy only."""
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_generation_anchor import read_anchor
from wallet_gte_local_generation import capture_generation,validate_generation
from wallet_gte_localized_availability import FLAGS
def render_availability_v2(pair,anchor,context):
    out=dict(status="hold",**dict.fromkeys(FLAGS,False))
    expected=receiver_context()
    if type(context) is not dict or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    a=read_anchor(anchor);row=capture_generation(pair)
    if a is None or row is None:out["status"]="local-evidence-unavailable";return out
    if type(row) is not tuple or len(row)!=4 or type(row[3]) is not int or row[3]<1:return out
    if a!=context["generation"] or row[3]!=context["generation"]:out["status"]="local-generation-hold";return out
    if validate_generation(row,a,context["recipient_context_digest"])["category"]=="local-generation-match":out["status"]="local-observations-match"
    return out
