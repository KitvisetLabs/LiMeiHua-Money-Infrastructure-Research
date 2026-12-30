import unittest
from wallet_model_observed_preflight import observed,assess,FIELDS
class ObservedPreflightTests(unittest.TestCase):
    def test_actual_metadata_snapshot_unknown(self):
        r=observed();self.assertEqual(r["metadata_revision"],"1589ebaad349c28fa53ee02584ff0b48c1728522")
        self.assertEqual(r["declared_license_label"],"mit");self.assertEqual(set(r["actual_evidence"]),FIELDS)
        a=assess(r);self.assertEqual(a["category"],"unavailable")
        for k in ("actual_model_run_eligible","model_executed","real_transfer"):self.assertIs(a[k],False)
    def test_metadata_not_execution_evidence(self):
        r=observed();r["actual_evidence"]={k:True for k in FIELDS};self.assertEqual(assess(r)["category"],"hold")
        for k in ("actual_model_run_eligible","model_executed"):
            r=observed();r[k]=True;self.assertEqual(assess(r)["category"],"hold")
    def test_wrong_revision_or_source(self):
        r=observed();r["metadata_revision"]="unknown";self.assertEqual(assess(r)["category"],"hold")
        r=observed();r["source_card"]="unverified";self.assertEqual(assess(r)["category"],"hold")
if __name__=="__main__":unittest.main()
