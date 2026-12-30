import unittest,hashlib
from pathlib import Path
from wallet_retrieval_raw_manifest import evaluate_raw
class RawManifestTests(unittest.TestCase):
    def test_original_actual_bytes_and_mismatching_pin(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        pin=hashlib.sha256(raw).hexdigest()
        self.assertEqual(evaluate_raw(raw,pin,"past-local","en",["wallet","receipt"])["source_id"],"fixture-past-en")
        self.assertEqual(evaluate_raw(raw+b" ",pin,"past-local","en",["wallet","receipt"])["category"],"hold")
    def test_duplicate_even_with_recomputed_matching_hash(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        bad=raw.replace(b'"version": 1',b'"version": 1, "version": 1',1)
        self.assertNotEqual(bad,raw)
        got=evaluate_raw(bad,hashlib.sha256(bad).hexdigest(),"past-local","en",["wallet","receipt"])
        self.assertEqual(got,dict(category="hold",source_id=None,financial_authority=False,model_executed=False))
if __name__=="__main__":unittest.main()
