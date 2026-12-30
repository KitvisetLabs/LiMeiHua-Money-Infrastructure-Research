import unittest,hashlib
from pathlib import Path
from wallet_retrieval_raw_manifest import evaluate_raw
from wallet_retrieval_frozen_manifest import evaluate_frozen,EXPECTED_DIGEST
class FrozenManifestTests(unittest.TestCase):
    def test_actual_frozen_fixture_and_python_hash(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(),EXPECTED_DIGEST)
        self.assertEqual(evaluate_frozen(raw,"past-local","en",["wallet","receipt"])["source_id"],"fixture-past-en")
    def test_cochanged_schema_valid_hash_is_not_frozen_evidence(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        changed=raw+b" "
        self.assertEqual(evaluate_raw(changed,hashlib.sha256(changed).hexdigest(),"past-local","en",["wallet","receipt"])["category"],"synthetic-source-only")
        self.assertEqual(evaluate_frozen(changed,"past-local","en",["wallet","receipt"]),dict(category="hold",source_id=None,financial_authority=False,model_executed=False))
if __name__=="__main__":unittest.main()
