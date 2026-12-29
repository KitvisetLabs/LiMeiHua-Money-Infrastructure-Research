import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_reconciliation import reconcile
class ReadConditionsTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?)",("campaign-fixture-a","once","subject-fixture-a","proof-fixture-a"));self.db.commit();migrate_v1_to_v2(self.db)
    def query(self,**kw):
        q=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",language="en");return reconcile(self.db,**(q|kw))
    def test_legacy(self):
        r=self.query(language="th");self.assertEqual(r["state"],"legacy-context");self.assertFalse(r["retry_authorized"]);self.assertFalse(r["identity_verified"])
    def test_current(self):
        self.db.execute("UPDATE fixture_claims SET context_version='v2'");self.db.commit();self.assertEqual(self.query()["state"],"observed-fixture")
    def test_unknown(self):
        self.db.execute("UPDATE fixture_claims SET context_version='v3'");self.assertEqual(self.query()["state"],"unavailable")
    def test_malformed_schema(self):
        self.db.execute("DROP TABLE fixture_claims");self.db.execute("CREATE TABLE fixture_claims(campaign TEXT,period TEXT,subject TEXT,proof TEXT,context_version TEXT)")
        self.assertEqual(self.query()["state"],"unavailable")
    def test_legacy_conflict(self):
        self.assertEqual(self.query(subject="subject-fixture-b")["state"],"proof-conflict")
    def test_read_only(self):
        changes=self.db.total_changes;self.query();self.assertEqual(self.db.total_changes,changes)
if __name__=="__main__":unittest.main(verbosity=2)
