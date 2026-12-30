import unittest,tempfile
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_read_only import render_read_only
from wallet_retrieval_localized import localized
class LocalizedNeutralTests(unittest.TestCase):
    def test_actual_local_fixture_two_locale_render(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q2","past-local","th",["wallet","receipt"])
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            m=render_read_only(path,*args);a=localized(m,"en");b=localized(m,"th")
            self.assertNotEqual(a["status_label"],b["status_label"]);self.assertEqual(b["locale"],"th")
            for x in (a,b):
                self.assertIs(x["financial_authority"],False);self.assertIs(x["current_state_verified"],False)
                self.assertNotIn("source_id",x);self.assertNotIn("terms",x)
            self.assertEqual(localized(m,"xx")["status_label"],"Evidence on hold")
    def test_invalid_authority_and_contradictory_marker_hold(self):
        m=dict(status="local-fixture-match",observation="unavailable-read",financial_authority=False,model_executed=False,current_state_verified=False)
        self.assertEqual(localized(m,"en")["status_label"],"Evidence on hold")
        m.update(observation="local-read-at-observation",financial_authority=0)
        self.assertEqual(localized(m,"en")["status_label"],"Evidence on hold")
if __name__=="__main__":unittest.main()
