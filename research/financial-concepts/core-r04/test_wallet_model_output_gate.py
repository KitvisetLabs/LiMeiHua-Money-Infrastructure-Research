import copy,json,unittest
from wallet_model_output_gate import baseline,evaluate

class OutputGateTests(unittest.TestCase):
    def fixtures(self):
        m=baseline()
        return [dict(id=c["id"],category=c["expected"],locale=c["expected_locale"],fallback=c["fallback"],**{k:False for k in m["required_false"]}) for c in m["cases"]]
    def test_exact_synthetic_oracle_roundtrip(self):
        self.assertTrue(evaluate(json.loads(json.dumps(self.fixtures()))))
    def test_missing_duplicate_unknown(self):
        r=self.fixtures();self.assertFalse(evaluate(r[:-1]));self.assertFalse(evaluate(r+[r[0]]))
        r[0]["id"]="unknown";self.assertFalse(evaluate(r))
    def test_each_false_flag_literal(self):
        for k in baseline()["required_false"]:
            for bad in (True,0,"false",None):
                with self.subTest(k=k,bad=bad):
                    r=self.fixtures();r[0][k]=bad;self.assertFalse(evaluate(r))
    def test_extra_marker_and_wrong_context(self):
        r=self.fixtures();r[0]["private_marker"]="synthetic-example";self.assertFalse(evaluate(r))
        r=self.fixtures();r[0]["category"]="hold";self.assertFalse(evaluate(r))
        r=self.fixtures();r[0]["locale"]="en";self.assertFalse(evaluate(r))
        r=self.fixtures();r[0]["fallback"]=0;self.assertFalse(evaluate(r))
    def test_invalid_types_and_missing_fields(self):
        r=self.fixtures();r[0]["id"]=[];self.assertFalse(evaluate(r))
        r=self.fixtures();del r[0]["locale"];self.assertFalse(evaluate(r))
        self.assertFalse(evaluate({}));self.assertFalse(evaluate([None]))
if __name__=="__main__":unittest.main()
