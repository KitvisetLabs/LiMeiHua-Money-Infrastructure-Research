"""Combine synthetic separate observations without claiming simultaneity."""
from wallet_gte_recipient_envelope import read_envelope
from wallet_gte_selection_frozen_digest import read_frozen_selection
from wallet_gte_selection_receipt import PURPOSE
def combine(envelope,selection):
    out=dict(category="hold",simultaneous_state_verified=False,current_state_verified=False,recipient_authenticated=False,artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
    e= dict(category="synthetic-envelope-match",recipient_authenticated=False,artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
    s= dict(category="metadata-selection-only",artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
    if type(envelope) is dict and type(selection) is dict and envelope==e and selection==s and all(envelope[k] is False for k in e if k!="category") and all(selection[k] is False for k in s if k!="category"):
        out["category"]="separate-local-observations-match"
    return out
def read_separately(envelope_path,selection_path,expected_envelope_digest):
    e=read_envelope(envelope_path,expected_envelope_digest)
    s=read_frozen_selection(selection_path,PURPOSE)
    return combine(e,s)
