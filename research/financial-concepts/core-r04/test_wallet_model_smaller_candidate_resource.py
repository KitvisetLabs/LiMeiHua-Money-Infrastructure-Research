import unittest
from decimal import Decimal as D
from wallet_model_smaller_candidate_resource import observed,compare
class SmallerCandidateTests(unittest.TestCase):
    def test_actual_smaller_metadata_not_fit(self):
        x=compare(observed());self.assertEqual(x["category"],"metadata-size-only")
        self.assertEqual(x["decimal_gb"],D("13.761353259"));self.assertEqual(x["repository_difference"],27621094762)
        for k in ("actual_model_run_eligible","model_executed","local_runtime_fit_verified"):self.assertIs(x[k],False)
    def test_unknown_resources_and_changed_revision(self):
        for k,v in (("actual_artifact_bytes_verified",True),("local_resources_verified",True),("revision","wrong"),("actual_model_run_eligible",True)):
            r=observed();r[k]=v;self.assertEqual(compare(r)["category"],"hold")
if __name__=="__main__":unittest.main()
