import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_reconciliation import reconcile,MESSAGES as CLAIM
from status_view import view,MESSAGES as STATUS
from nine_lane_status_view import render,resolve_locale
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a")
class LocaleConsistencyTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def views(self,raw):return [reconcile(self.db,**P,language=raw),view("no-consent",raw),render("09","fixture-observed",raw)]
    def test_common_thai(self):self.assertTrue(all(v["locale"]=="th" and not v["fallback"] for v in self.views("th-TH")))
    def test_common_english(self):self.assertTrue(all(v["locale"]=="en" and not v["fallback"] for v in self.views("en-GB")))
    def test_common_unsupported(self):self.assertTrue(all(v["locale"]=="en" and v["fallback"] for v in self.views("ja-JP")))
    def test_malformed(self):self.assertTrue(all(v["fallback"] for v in self.views({"lang":"th"})))
    def test_parity(self):
        self.assertEqual(set(CLAIM["en"]),set(CLAIM["th"]));self.assertEqual(set(STATUS["en"]),set(STATUS["th"]))
    def test_safety(self):
        a,b,c=self.views("th-TH");self.assertFalse(a["real_transfer"]);self.assertFalse(a["retry_authorized"]);self.assertFalse(b["real_transfer"]);self.assertFalse(c["actual_authorized"])
if __name__=="__main__":unittest.main(verbosity=2)
