"""Offline fixture admission marker, not verified model origin."""
from wallet_model_receiver_response_digest import evaluate_receiver
ORIGIN=b'["lmh-model-evaluation-origin",1,"deterministic-host-fixture","model-not-run"]'
def admission(raw,expected_scope,manifest_bytes,manifest_digest,response_digest,origin_claim,expected_origin):
    result=dict(category="hold",local_fixture_admitted=False,model_executed=False,
                origin_authenticated=False,real_transfer=False,identity_verified=False)
    if origin_claim is None or expected_origin is None:
        result["category"]="unavailable";return result
    if type(origin_claim) is not bytes or type(expected_origin) is not bytes:return result
    if origin_claim!=ORIGIN or expected_origin!=ORIGIN:return result
    if not evaluate_receiver(raw,expected_scope,manifest_bytes,manifest_digest,response_digest):return result
    result.update(category="local-fixture-only",local_fixture_admitted=True)
    return result
