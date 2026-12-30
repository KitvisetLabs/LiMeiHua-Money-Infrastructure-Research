import unittest
from wallet_model_retrieval_fixture import manifest
from wallet_retrieval_strict_source import admit_retrieval
class StrictSourceTests(unittest.TestCase):
    def test_original_cases(self):
        m=manifest()
        for q in m["cases"]:
            got=admit_retrieval(m["documents"],q["scope"],q["locale"],q["terms"])
            self.assertEqual(got["source_id"],q["expected"])
            self.assertFalse(got["financial_authority"]);self.assertFalse(got["model_executed"])
    def test_global_invalid_manifest_holds_even_irrelevant_scope(self):
        d=manifest()["documents"]
        bad=[d+[dict(d[1],id=d[0]["id"])],d+[dict(d[1],id="fixture-extra",terms=["x","x"])],d+[dict(d[1],id="fixture-extra",financial_authority=True)],d+[{}],d+[None],d+[dict(d[1],id=1)]]
        for docs in bad:
            self.assertEqual(admit_retrieval(docs,"past-local","en",["wallet","receipt"]),dict(category="hold",source_id=None,financial_authority=False,model_executed=False))
        self.assertEqual(admit_retrieval(d,"past-local","en",["wallet","wallet"])["category"],"hold")
        self.assertEqual(admit_retrieval(d,"unknown","en",["wallet"])["category"],"unavailable")
if __name__=="__main__":unittest.main()
