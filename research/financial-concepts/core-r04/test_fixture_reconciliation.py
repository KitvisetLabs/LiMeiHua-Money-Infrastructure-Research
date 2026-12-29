import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_reconciliation import reconcile

class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-a","2026-12","subject-fixture-a","proof-fixture-a","v2"));self.db.commit()
    def query(self,**kw):
        p=dict(campaign="campaign-fixture-a",period="2026-12",subject="subject-fixture-a",proof="proof-fixture-a",language="th")
        return reconcile(self.db,**(p|kw))
    def test_exact(self):self.assertEqual(self.query()["state"],"observed-fixture")
    def test_missing(self):
        r=self.query(subject="subject-fixture-b",proof="proof-fixture-b")
        self.assertEqual(r["state"],"not-observed");self.assertFalse(r["retry_authorized"])
    def test_conflicts(self):
        self.assertEqual(self.query(proof="proof-fixture-b")["state"],"subject-period-conflict")
        self.assertEqual(self.query(subject="subject-fixture-b")["state"],"proof-conflict")
    def test_unavailable(self):
        self.db.execute("PRAGMA user_version=1")
        self.assertEqual(self.query()["state"],"unavailable")
    def test_closed_db(self):
        self.db.close();self.assertEqual(self.query()["state"],"unavailable")
    def test_read_only(self):
        baseline=self.db.total_changes
        for _ in range(3):self.query()
        self.assertEqual(self.db.total_changes,baseline)
    def test_locale_fallback(self):
        self.assertEqual(self.query(language="ja")["locale"],"en");self.assertTrue(self.query(language="ja")["fallback"])
    def test_invalid_production(self):
        self.assertEqual(self.query(campaign="production")["state"],"invalid-context")
    def test_no_real_effect(self):
        r=self.query()
        self.assertFalse(r["real_transfer"]);self.assertFalse(r["identity_verified"]);self.assertTrue(r["can_exit"])
if __name__=="__main__":unittest.main()
