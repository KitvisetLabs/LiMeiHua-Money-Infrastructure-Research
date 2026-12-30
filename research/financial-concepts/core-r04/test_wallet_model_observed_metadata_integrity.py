import hashlib,unittest
from pathlib import Path
from wallet_model_observed_metadata_integrity import EXPECTED,inspect
class ObservedIntegrityTests(unittest.TestCase):
    def raw(self):return Path(__file__).with_name("observed_model_preflight_v1.json").read_bytes()
    def test_actual_exact_metadata_bytes_still_unavailable(self):
        raw=self.raw();self.assertEqual(hashlib.sha256(raw).hexdigest(),EXPECTED);x=inspect(raw,EXPECTED)
        self.assertEqual(x["category"],"unavailable");self.assertIs(x["metadata_integrity_verified"],True)
        for k in ("actual_model_run_eligible","model_executed","real_transfer"):self.assertIs(x[k],False)
    def test_cochange_and_unknown(self):
        raw=self.raw()
        for bad in (raw+b" ",raw.replace(b'"model_executed": false',b'"model_executed": true'),bytearray(raw)):
            self.assertEqual(inspect(bad,EXPECTED)["category"],"hold")
            self.assertEqual(inspect(bad,hashlib.sha256(bad).hexdigest())["category"],"hold")
        self.assertIs(inspect(None,EXPECTED)["metadata_integrity_verified"],False)
        self.assertIs(inspect(raw,None)["metadata_integrity_verified"],False)
    def test_fixed_expected_digest_independent(self):
        raw=self.raw();self.assertIs(inspect(raw,"0"*64)["metadata_integrity_verified"],False)
if __name__=="__main__":unittest.main()
