import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_store_panel import audit_store_status
class FixtureStorePanelTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def insert(self,subject,context="v2"):
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-a","once",subject,"proof-fixture-"+subject[-1],context))
    def state(self,**kwargs):
        r=audit_store_status(self.db,**kwargs);self.assertFalse(r["retry_authorized"]);self.assertNotIn("rows_scanned",r);return r["state"]
    def test_empty_then_present(self):
        self.assertEqual(self.state(locale="th"),"empty-fixture-store");self.insert("subject-fixture-a");self.db.commit()
        self.assertEqual(self.state(locale="en"),"fixture-shape-consistent")
    def test_caller_rollback(self):
        self.insert("subject-fixture-a");self.assertEqual(self.state(),"review");self.assertTrue(self.db.in_transaction)
        self.db.rollback();self.assertEqual(self.state(),"empty-fixture-store")
    def test_legacy_and_bound(self):
        self.insert("subject-fixture-a","v1");self.insert("subject-fixture-b");self.db.commit()
        self.assertEqual(self.state(max_rows=1),"incomplete");self.assertEqual(self.state(max_rows=2),"review")
    def test_schema_and_invalid_limit(self):
        self.db.execute("DROP TABLE fixture_claims");self.assertEqual(self.state(),"schema-unavailable")
        self.assertEqual(self.state(max_rows=True),"invalid-limit")
    def test_query_only(self):
        self.db.execute("PRAGMA query_only=ON");self.assertEqual(self.state(),"empty-fixture-store");self.assertFalse(self.db.in_transaction)
if __name__=="__main__":unittest.main()
