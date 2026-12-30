import unittest
from wallet_model_publisher_metadata_refresh import refresh,compare
class PublisherRefreshTests(unittest.TestCase):
    def test_actual_publisher_metadata_matches_registry(self):
        x=compare(refresh());self.assertEqual(x["category"],"metadata-match-only");self.assertIs(x["metadata_revision_match"],True)
        for k in ("actual_model_run_eligible","model_executed","real_transfer"):self.assertIs(x[k],False)
    def test_mismatch_unavailable_and_fabricated_artifact(self):
        self.assertEqual(compare(None)["category"],"unavailable")
        for k,v in (("revision","wrong"),("license_tag","apache"),("last_modified","later"),("actual_artifact_bytes_verified",True),("pipeline_tag","text-only")):
            r=refresh();r[k]=v;self.assertEqual(compare(r)["category"],"hold")
if __name__=="__main__":unittest.main()
