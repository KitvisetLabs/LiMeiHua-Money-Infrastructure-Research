"""Synthetic purpose/recipient binding for local metadata-only presentation."""
from wallet_gte_selection_frozen_digest import EXPECTED_SELECTION_DIGEST,read_frozen_selection
from wallet_gte_selection_receipt import PURPOSE
RECIPIENT="fixture-wallet-research-reader"
def expected_context():
    return dict(recipient=RECIPIENT,purpose=PURPOSE,source_selection_digest=EXPECTED_SELECTION_DIGEST)
def present_selection(path,context):
    out=dict(category="hold",artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False,recipient_authenticated=False)
    expected=expected_context()
    if type(context) is not dict or set(context)!=set(expected) or any(type(context[k]) is not str or context[k]!=expected[k] for k in expected):return out
    result=read_frozen_selection(path,context["purpose"])
    if result["category"]=="metadata-selection-only":out["category"]="synthetic-recipient-context-match"
    return out
