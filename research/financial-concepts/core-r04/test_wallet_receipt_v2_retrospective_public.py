import tempfile,unittest,sqlite3
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from test_wallet_receipt_v2_rechecked_capture import V2RecheckTests
from test_wallet_receipt_v2_paired_content import PIN
from test_wallet_receipt_v2_public_observation_pair import FIRST,SECOND
from test_wallet_receipt_v2_distinct_capture import SCOPE
from wallet_receipt_v2_retrospective_public import retrospective_public
class V2RetrospectiveTests(unittest.TestCase):
    def call(self,p,a,lang="th"):
        return retrospective_public(p,a,scope_bytes=SCOPE,previous=FIRST,current=SECOND,content_bytes=PIN,locale=lang)
    def test_actual_post_final_change_explicitly_past(self):
        from wallet_receipt_v2_rechecked_capture import rechecked_capture_public
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";V2RecheckTests().make(p,a)
            def staged(*args,**kwargs):
                x=rechecked_capture_public(*args,**kwargs)
                with closing(sqlite3.connect(a)) as db:db.execute("UPDATE fixture_pair_content SET digest='changed'");db.commit()
                return x
            with patch("wallet_receipt_v2_retrospective_public.rechecked_capture_public",side_effect=staged):
                out=self.call(p,a)
            self.assertEqual(out["category"],"past-local-only");self.assertIn("สถานะปัจจุบันยังไม่ยืนยัน",out["message"])
            self.assertFalse(out["current_state_verified"]);self.assertFalse(out["fresh_generation_verified"])
            self.assertEqual(self.call(p,a)["category"],"hold")
    def test_english_past_receipt_only(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";V2RecheckTests().make(p,a)
            x=self.call(p,a,"unknown")
            self.assertEqual(x["category"],"past-local-only");self.assertIn("Current state unverified",x["message"])
            self.assertTrue(x["fallback"]);self.assertFalse(x["current_state_verified"])
    def test_unavailable_unchanged(self):
        x=self.call(None,None);self.assertEqual(x["category"],"unavailable");self.assertFalse(x["current_state_verified"])
if __name__=="__main__":unittest.main()
