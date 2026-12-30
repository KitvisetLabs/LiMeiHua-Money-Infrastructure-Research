"""Read-only observed metadata snapshot; unknown never means mock complete."""
import json
from pathlib import Path
FIELDS={"artifact_revision_bytes","license_scope_verified","local_resource_verified","offline_execution_scope_verified","privacy_scope_verified"}
def observed():
    return json.loads(Path(__file__).with_name("observed_model_preflight_v1.json").read_text())
def assess(snapshot,*,expected_snapshot=None):
    out=dict(category="hold",actual_model_run_eligible=False,model_executed=False,real_transfer=False)
    if type(snapshot) is not dict:return out
    expected=observed() if expected_snapshot is None else expected_snapshot
    if set(snapshot)!=set(expected):return out
    for k in set(expected)-{"actual_evidence","actual_model_run_eligible","model_executed"}:
        if snapshot[k]!=expected[k]:return out
    if snapshot["actual_model_run_eligible"] is not False or snapshot["model_executed"] is not False:return out
    ev=snapshot["actual_evidence"]
    if type(ev) is not dict or set(ev)!=FIELDS:return out
    if any(ev[k] is not None for k in FIELDS):return out
    out["category"]="unavailable";return out
