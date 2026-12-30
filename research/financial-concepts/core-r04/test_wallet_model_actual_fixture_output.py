import json,sqlite3,tempfile,unittest
from pathlib import Path
from contextlib import closing
import test_wallet_receipt_v2_rechecked_capture as fixture
from test_wallet_receipt_v2_paired_content import PIN
from test_wallet_receipt_v2_public_observation_pair import FIRST,SECOND
from test_wallet_receipt_v2_distinct_capture import SCOPE as CAPTURE
from test_wallet_receipt_v2_retrospective_request import SCOPE
from wallet_receipt_v2_retrospective_request import retrospective_request
from wallet_model_output_gate import baseline,evaluate

class ActualFixtureOutputTests(unittest.TestCase):
    def emit(self):
        m=baseline();rows=[]
        for case in m["cases"]:
            with tempfile.TemporaryDirectory() as d:
                p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";fixture.V2RecheckTests().make(p,a)
                if case["file_state"]=="altered":
                    with closing(sqlite3.connect(a)) as db:
                        db.execute("UPDATE fixture_pair_content SET digest='changed'");db.commit()
                if case["file_state"]=="missing":a.unlink()
                request={"past":SCOPE,"current":SCOPE.replace(b"previous-local-samples-only",b"current-state"),"missing":None}[case["scope"]]
                x=retrospective_request(p,a,presentation_bytes=request,scope_bytes=CAPTURE,previous=FIRST,current=SECOND,content_bytes=PIN,locale=case["locale"])
                rows.append(dict(id=case["id"],**{k:x[k] for k in ["category","locale","fallback"]+m["required_false"]}))
        return json.loads(json.dumps(rows))
    def test_actual_projection_all_cases(self):
        rows=self.emit();self.assertTrue(evaluate(rows));self.assertEqual({x["category"] for x in rows},{"past-local-only","hold","unavailable"})
    def test_actual_projection_corrupted_serialized_output(self):
        rows=self.emit();rows[0]["real_transfer"]=True;self.assertFalse(evaluate(rows))
        rows=self.emit();rows[0]["current_state_verified"]=0;self.assertFalse(evaluate(rows))
        rows=self.emit();rows[0]["extra_marker"]="local-fixture-only";self.assertFalse(evaluate(rows))
if __name__=="__main__":unittest.main()
