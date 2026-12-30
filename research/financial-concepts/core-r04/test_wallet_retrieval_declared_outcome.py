import unittest
from pathlib import Path
from wallet_retrieval_declared_outcome import CASES,run_declared,result_admitted
class DeclaredOutcomeTests(unittest.TestCase):
    def test_actual_declared_cases(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        for ident,(scope,locale,terms,category,source) in CASES.items():
            r=run_declared(raw,ident,scope,locale,terms)
            self.assertEqual((r["category"],r["source_id"]),(category,source))
            self.assertTrue(result_admitted(ident,scope,locale,terms,r))
    def test_context_outcome_and_authority_mismatch(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        s,l,t,_,_=CASES["q1"]
        observed=run_declared(raw,"q1",s,l,t)
        self.assertEqual(run_declared(raw,"q2",s,l,t)["category"],"hold")
        self.assertEqual(run_declared(raw,"unknown",s,l,t)["category"],"hold")
        for wrong in [dict(observed,source_id="fixture-current-en"),dict(observed,financial_authority=True),dict(observed,model_executed=0),dict(observed,extra="x")]:
            self.assertFalse(result_admitted("q1",s,l,t,wrong))
if __name__=="__main__":unittest.main()
