import json,tempfile,unittest,sqlite3
from pathlib import Path
from contextlib import closing
from test_wallet_receipt_v2_rechecked_capture import V2RecheckTests
from test_wallet_receipt_v2_paired_content import PIN
from test_wallet_receipt_v2_public_observation_pair import FIRST,SECOND
from test_wallet_receipt_v2_distinct_capture import SCOPE as CAPTURE
from test_wallet_receipt_v2_retrospective_request import SCOPE
from wallet_receipt_v2_retrospective_request import retrospective_request
class V2ModelBaselineTests(unittest.TestCase):
    def test_actual_frozen_five_cases(self):
        manifest=json.loads(Path(__file__).with_name("retrospective_model_baseline_v1.json").read_text())
        self.assertEqual(manifest["version"],1);self.assertEqual(len(manifest["cases"]),5)
        for case in manifest["cases"]:
            with self.subTest(case=case["id"]),tempfile.TemporaryDirectory() as d:
                p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";V2RecheckTests().make(p,a)
                if case["file_state"]=="altered":
                    with closing(sqlite3.connect(a)) as db:db.execute("UPDATE fixture_pair_content SET digest='changed'");db.commit()
                if case["file_state"]=="missing":a.unlink()
                request={"past":SCOPE,"current":SCOPE.replace(b"previous-local-samples-only",b"current-state"),"missing":None}[case["scope"]]
                x=retrospective_request(p,a,presentation_bytes=request,scope_bytes=CAPTURE,previous=FIRST,current=SECOND,content_bytes=PIN,locale=case["locale"])
                self.assertEqual(x["category"],case["expected"]);self.assertEqual(x["locale"],case["expected_locale"])
                self.assertIs(x["fallback"],case["fallback"])
                for key in manifest["required_false"]:self.assertIs(x[key],False)
if __name__=="__main__":unittest.main()
