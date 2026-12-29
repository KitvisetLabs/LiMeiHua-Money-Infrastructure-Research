import sqlite3,unittest
from datetime import date
from migration_period import create_v1,migrate_v1_to_v2,derive_period
from fixture_reconciliation import reconcile
from fixture_claim_keys import fixture_period_key
P=dict(campaign="campaign-fixture-a",subject="subject-fixture-b",proof="proof-fixture-c",language="en")
class PeriodShapeTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def test_supported(self):
        for s in ("once","2026-12","2024-02-29","weekly:2026-12-01","biweekly:2026-12-01"):self.assertTrue(fixture_period_key(s))
    def test_malformed(self):
        for s in ("2026-13","2025-02-29","weekly:2026-12","2026-12-01\n","2026-W01","",123):self.assertFalse(fixture_period_key(s))
    def test_bad_query(self):self.assertEqual(reconcile(self.db,**P,period="2026-02-31")["state"],"invalid-context")
    def test_stored_malformed_period(self):
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",(P["campaign"],"invalid",P["subject"],P["proof"],"v1"));self.db.commit()
        self.assertEqual(reconcile(self.db,**P,period="once")["state"],"unavailable")
    def test_stored_malformed_alias(self):
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-","once",P["subject"],P["proof"],"v1"));self.db.commit()
        self.assertEqual(reconcile(self.db,**P,period="once")["state"],"unavailable")
    def test_padding(self):
        a=date(12,2,1);self.assertEqual(derive_period("monthly",a,a,a),"0012-02");self.assertTrue(fixture_period_key("0012-02"))
if __name__=="__main__":unittest.main(verbosity=2)
