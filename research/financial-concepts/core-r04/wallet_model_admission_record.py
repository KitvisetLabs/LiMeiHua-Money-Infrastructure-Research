"""Original local fixture record projection, not model/identity authentication."""
import json,re
from wallet_model_baseline_digest import EXPECTED
from wallet_model_origin_admission import admission,ORIGIN
def record(raw,expected_scope,manifest_bytes,manifest_digest,response_digest,origin_claim,expected_origin):
    a=admission(raw,expected_scope,manifest_bytes,manifest_digest,response_digest,origin_claim,expected_origin)
    if a["category"]!="local-fixture-only":return None
    return json.dumps(dict(version=1,kind="local-fixture-admission",manifest_digest=manifest_digest,
                           response_digest=response_digest,**a),sort_keys=True,separators=(",",":")).encode()
def valid_record(raw,expected_response_digest):
    if type(raw) is not bytes or type(expected_response_digest) is not str:return False
    if re.fullmatch(r"[0-9a-f]{64}",expected_response_digest) is None:return False
    expected=dict(version=1,kind="local-fixture-admission",manifest_digest=EXPECTED,
                  response_digest=expected_response_digest,category="local-fixture-only",local_fixture_admitted=True,
                  model_executed=False,origin_authenticated=False,real_transfer=False,identity_verified=False)
    return raw==json.dumps(expected,sort_keys=True,separators=(",",":")).encode()
