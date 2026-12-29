import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from nine_lane_status_view import render,reconcile_claim_view,resolve_locale
from fixture_reconciliation import MESSAGES
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a")
class LocalePortabilityTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(P[k] for k in ("campaign","period","subject","proof"))+("v2",));self.db.commit()
    def test_device_thai_tag(self):
        v=reconcile_claim_view(self.db,lane="08",**P,device_language="th-TH");self.assertEqual(v["locale"],"th");self.assertFalse(v["fallback"]);self.assertEqual(v["detail_message"],MESSAGES["th"]["observed-fixture"])
    def test_manual_override(self):
        v=reconcile_claim_view(self.db,lane="05",**P,device_language="th-TH",manual_language="en-GB");self.assertEqual(v["locale"],"en");self.assertFalse(v["fallback"])
    def test_unsupported(self):
        v=render("09","fixture-observed","ja-JP");self.assertEqual(v["locale"],"en");self.assertTrue(v["fallback"])
    def test_malformed(self):self.assertEqual(resolve_locale(["th"]),("en",True));self.assertEqual(resolve_locale("th-XYZ"),("en",True))
    def test_case(self):self.assertEqual(resolve_locale("TH-th"),("th",False))
    def test_safety(self):
        v=reconcile_claim_view(self.db,lane="08",**P,device_language="en-US");self.assertFalse(v["actual_authorized"]);self.assertFalse(v["can_retry"]);self.assertFalse(v["translation_reviewed"])
if __name__=="__main__":unittest.main(verbosity=2)
