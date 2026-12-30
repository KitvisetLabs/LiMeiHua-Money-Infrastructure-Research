"""Neutral synthetic availability marker, no data/path disclosure."""
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_generation_anchor import read_anchor
from wallet_gte_local_generation import capture_generation,validate_generation
def render_availability(pair,anchor,context):
    out=dict(status="hold",global_current_verified=False,financial_authority=False,recipient_authenticated=False,model_executed=False,rights_verified=False,artifact_bytes_verified=False)
    expected=receiver_context()
    if type(context) is not dict or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    a=read_anchor(anchor);row=capture_generation(pair)
    if a is None or row is None:out["status"]="local-evidence-unavailable";return out
    if a!=context["generation"] or row[3]!=context["generation"]:out["status"]="local-generation-hold";return out
    if validate_generation(row,a,context["recipient_context_digest"])["category"]=="local-generation-match":out["status"]="local-observations-match"
    return out
