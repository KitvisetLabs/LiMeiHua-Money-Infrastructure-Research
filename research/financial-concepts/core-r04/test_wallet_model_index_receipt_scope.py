import unittest
from wallet_model_index_receipt_scope import observed,compare
class IndexReceiptTests(unittest.TestCase):
    def test_actual_route_observation_not_body(self):
        x=compare(observed());self.assertEqual(x["category"],"route-metadata-only");self.assertIs(x["route_metadata_observed"],True)
        for k in ("index_content_verified","actual_model_run_eligible","model_executed"):self.assertIs(x[k],False)
    def test_fabricated_index_or_wrong_etag(self):
        self.assertEqual(compare(None)["category"],"unavailable")
        for k,v in (("accessible_mapping_body",{}),("actual_index_bytes_verified",True),("observed_redirect_etag_label","wrong"),("actual_weight_bytes_verified",True),("actual_model_run_eligible",True)):
            r=observed();r[k]=v;self.assertEqual(compare(r)["category"],"hold")
if __name__=="__main__":unittest.main()
