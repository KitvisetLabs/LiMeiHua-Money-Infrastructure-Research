import unittest
from wallet_model_retrieval_fixture import manifest,retrieve
class RetrievalFixtureTests(unittest.TestCase):
    def test_actual_deterministic_scope_filtered_cases(self):
        m=manifest()
        for q in m["cases"]:
            x=retrieve(m["documents"],q["scope"],q["locale"],q["terms"]);self.assertEqual(x["source_id"],q["expected"])
            self.assertIs(x["financial_authority"],False);self.assertIs(x["model_executed"],False)
    def test_adverse_lexical_distractor_and_tie(self):
        m=manifest();q=m["cases"][0]
        d=m["documents"];scores=[len(set(q["terms"])&set(x["terms"])) for x in d]
        self.assertGreater(scores[1],scores[0])
        self.assertEqual(retrieve(d,q["scope"],q["locale"],q["terms"])["source_id"],"fixture-past-en")
        duplicate=dict(d[0],id="ambiguous")
        self.assertEqual(retrieve(d+[duplicate],q["scope"],q["locale"],q["terms"])["category"],"hold")
if __name__=="__main__":unittest.main()
