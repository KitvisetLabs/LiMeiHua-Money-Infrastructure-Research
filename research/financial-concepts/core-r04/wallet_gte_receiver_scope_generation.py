"""Synthetic receiver scope/generation binding; no authenticated role."""
from wallet_gte_receiver_generation import validate_receiver
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
def receiver_context():
    return dict(version=1,scope="synthetic-local-pair",recipient_context_digest=digest(expected_context()),generation=2)
def evaluate_context(pair,anchor,context):
    out=dict(category="hold",global_current_verified=False,financial_authority=False,recipient_authenticated=False,model_executed=False,rights_verified=False,artifact_bytes_verified=False)
    expected=receiver_context()
    if type(context) is not dict or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    r=validate_receiver(pair,anchor,context["generation"],context["recipient_context_digest"])
    if r["category"]=="local-generation-match":out["category"]="synthetic-receiver-scope-match"
    return out
