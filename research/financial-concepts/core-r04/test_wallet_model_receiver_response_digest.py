import hashlib,json,unittest
from pathlib import Path
import test_wallet_model_response_envelope as fixture
from wallet_model_output_gate import baseline
from wallet_model_response_envelope import SCOPE
from wallet_model_baseline_digest import EXPECTED
from wallet_model_receiver_response_digest import evaluate_receiver
def pack(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def digest(x):return hashlib.sha256(x).hexdigest()
class ReceiverResponseDigestTests(unittest.TestCase):
    def inputs(self):
        m=baseline()
        rows=[dict(id=c["id"],category=c["expected"],locale=c["expected_locale"],fallback=c["fallback"],**{k:False for k in m["required_false"]}) for c in m["cases"]]
        expected=digest(pack(dict(version=1,purpose="synthetic-offline-only",rows=rows)))
        actual=pack(fixture.ResponseEnvelopeTests().actual())
        return actual,Path(__file__).with_name("retrospective_model_baseline_v1.json").read_bytes(),expected
    def test_actual_matches_independent_oracle_bytes(self):
        raw,m,expected=self.inputs();self.assertTrue(evaluate_receiver(raw,SCOPE,m,EXPECTED,expected))
    def test_byte_change_and_cochange_counterexample(self):
        raw,m,expected=self.inputs();changed=raw+b" "
        self.assertFalse(evaluate_receiver(changed,SCOPE,m,EXPECTED,expected))
        self.assertTrue(evaluate_receiver(changed,SCOPE,m,EXPECTED,digest(changed)))
    def test_recomputed_digest_cannot_override_semantic_gate(self):
        raw,m,expected=self.inputs();changed=raw.replace(b'"real_transfer":false',b'"real_transfer":true',1)
        self.assertFalse(evaluate_receiver(changed,SCOPE,m,EXPECTED,digest(changed)))
        self.assertFalse(evaluate_receiver(raw,SCOPE,m,EXPECTED,None))
if __name__=="__main__":unittest.main()
