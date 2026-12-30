import unittest
from wallet_model_smaller_candidate_rights_scope import observed,compare
class SmallerRightsTests(unittest.TestCase):
    def test_actual_text_observed_not_compliance(self):
        x=compare(observed());self.assertEqual(x["category"],"rights-text-observed-only")
        self.assertIs(x["exact_rights_text_observed"],True);self.assertIs(x["actual_model_run_eligible"],False);self.assertIs(x["model_executed"],False)
    def test_unverified_artifacts_or_policy_mismatch_reject(self):
        for k,v in (("actual_use_compliance_verified",True),("actual_dependency_rights_verified",True),("index_mapping_body_verified",True),("exact_usage_policy_text_viewed",False),("actual_weight_bytes_verified",True),("revision","wrong"),("actual_model_run_eligible",True)):
            r=observed();r[k]=v;self.assertEqual(compare(r)["category"],"hold")
if __name__=="__main__":unittest.main()
