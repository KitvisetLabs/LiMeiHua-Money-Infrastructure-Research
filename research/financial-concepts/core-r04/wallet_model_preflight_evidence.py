"""Original synthetic evidence schema; no real model permission or execution."""
from wallet_model_admission_record import valid_record
FIELDS={"artifact_revision","license_scope","local_resource","offline_execution_scope","privacy_scope"}
SYNTHETIC=b'["lmh-model-preflight",1,"synthetic-only"]'
def preflight(record,response_digest,scope,evidence):
    result=dict(category="hold",fixture_preflight_complete=False,actual_model_run_eligible=False,
                model_executed=False,real_transfer=False,identity_verified=False)
    if record is None or response_digest is None or scope is None or evidence is None:
        result["category"]="unavailable";return result
    if type(scope) is not bytes or scope!=SYNTHETIC:return result
    if not valid_record(record,response_digest):return result
    if type(evidence) is not dict or set(evidence)!=FIELDS:return result
    if any(evidence[k] is not True for k in FIELDS):return result
    result.update(category="synthetic-preflight-only",fixture_preflight_complete=True)
    return result
