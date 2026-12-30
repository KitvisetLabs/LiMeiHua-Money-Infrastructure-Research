import unittest
from decimal import Decimal as D
from wallet_model_publisher_artifact_scope import observed,analyze
class PublisherArtifactTests(unittest.TestCase):
    def test_observed_sizes_not_runtime_fit(self):
        x=analyze(observed());self.assertEqual(x["category"],"metadata-size-only")
        self.assertEqual(x["decimal_gb"],D("510.304183238"));self.assertEqual(x["binary_gib"].quantize(D(".001")),D("475.258"));self.assertEqual(x["repository_weight_difference"],18754166)
        for k in ("local_runtime_fit_verified","actual_model_run_eligible","model_executed"):self.assertIs(x[k],False)
    def test_listing_not_actual_evidence(self):
        for k,v in (("exact_license_file_content_verified",True),("actual_weight_bytes_verified",True),("local_resources_verified",True),("listed_weight_shards",47),("actual_model_run_eligible",True)):
            r=observed();r[k]=v;self.assertEqual(analyze(r)["category"],"hold")
if __name__=="__main__":unittest.main()
