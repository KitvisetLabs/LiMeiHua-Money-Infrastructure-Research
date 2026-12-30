import unittest
from decimal import Decimal as D
from wallet_model_qwen9b_reference import observed,compare
class QwenReferenceTests(unittest.TestCase):
    def test_observed_rounded_listing(self):
        x=compare(observed());self.assertEqual(x["category"],"pinned-reference-only")
        self.assertEqual(x["listed_display_sum_gb"],D("19.32"));self.assertEqual(x["display_difference_gb"],D(".02"))
        for k in ("actual_model_run_eligible","model_executed","local_runtime_fit_verified"):self.assertIs(x[k],False)
    def test_no_fabricated_rights_fit_or_revision(self):
        for k,v in (("actual_weight_bytes_verified",True),("actual_dependency_rights_verified",True),("local_runtime_fit_verified",True),("revision","wrong"),("actual_model_run_eligible",True)):
            r=observed();r[k]=v;self.assertEqual(compare(r)["category"],"hold")
if __name__=="__main__":unittest.main()
