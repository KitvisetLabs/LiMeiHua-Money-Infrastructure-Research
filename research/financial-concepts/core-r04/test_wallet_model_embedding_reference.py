import unittest
from decimal import Decimal as D
from wallet_model_embedding_reference import observed,compare
class EmbeddingReferenceTests(unittest.TestCase):
    def test_actual_publisher_reference_not_retrieval_or_authority(self):
        x=compare(observed());self.assertEqual(x["category"],"retrieval-reference-only");self.assertEqual(x["display_size_difference_gb"],D(".02"))
        for k in ("actual_model_run_eligible","model_executed","financial_authority","retrieval_quality_verified"):self.assertIs(x[k],False)
    def test_wrong_role_or_fabricated_actual_evidence(self):
        for k,v in (("modality_label","financial-decision"),("exact_license_text_viewed",True),("actual_weight_bytes_verified",True),("local_runtime_fit_verified",True),("actual_model_run_eligible",True),("revision","wrong")):
            r=observed();r[k]=v;self.assertEqual(compare(r)["category"],"hold")
if __name__=="__main__":unittest.main()
