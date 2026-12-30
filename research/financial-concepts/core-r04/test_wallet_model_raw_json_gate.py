import json,unittest
import test_wallet_model_actual_fixture_output as fixture
from wallet_model_raw_json_gate import evaluate_bytes
class RawJSONGateTests(unittest.TestCase):
    def actual(self):
        return json.dumps(fixture.ActualFixtureOutputTests().emit(),separators=(",",":")).encode()
    def test_actual_raw_exact(self):
        self.assertTrue(evaluate_bytes(self.actual()))
    def test_duplicate_key_both_orderings(self):
        raw=self.actual();needle=b'"real_transfer":false'
        for bad in (b'"real_transfer":true,"real_transfer":false',b'"real_transfer":false,"real_transfer":true',b'"real_transfer":false,"real_transfer":false'):
            self.assertFalse(evaluate_bytes(raw.replace(needle,bad,1)))
    def test_encoding_types_and_boundary(self):
        raw=self.actual()
        for bad in (raw.decode(),bytearray(raw),b'\xff',raw+b' trailing',b' '*32769,raw.replace(b'false',b'NaN',1)):
            self.assertFalse(evaluate_bytes(bad))
if __name__=="__main__":unittest.main()
