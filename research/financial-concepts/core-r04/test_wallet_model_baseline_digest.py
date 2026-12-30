import json,unittest,hashlib
from pathlib import Path
import test_wallet_model_response_envelope as fixture
from wallet_model_response_envelope import SCOPE
from wallet_model_baseline_digest import EXPECTED,evaluate_pinned
class BaselineDigestTests(unittest.TestCase):
    def inputs(self):
        f=fixture.ResponseEnvelopeTests();return f.encode(f.actual()),Path(__file__).with_name("retrospective_model_baseline_v1.json").read_bytes()
    def test_actual_pinned_manifest(self):
        raw,m=self.inputs();self.assertEqual(hashlib.sha256(m).hexdigest(),EXPECTED);self.assertTrue(evaluate_pinned(raw,SCOPE,m,EXPECTED))
    def test_changed_bytes_and_cochange(self):
        raw,m=self.inputs()
        for bad in (m+b" ",m.replace(b"past-local-only",b"hold"),bytearray(m)):
            self.assertFalse(evaluate_pinned(raw,SCOPE,bad,EXPECTED))
            self.assertFalse(evaluate_pinned(raw,SCOPE,bad,hashlib.sha256(bad).hexdigest()))
    def test_missing_or_wrong_independent_pin(self):
        raw,m=self.inputs()
        for bad in (None,b"",EXPECTED.upper(),EXPECTED[:-1]+"0"):
            self.assertFalse(evaluate_pinned(raw,SCOPE,m,bad))
if __name__=="__main__":unittest.main()
