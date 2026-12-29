import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_store_audit import audit_fixture_store
class FixtureStoreAuditTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def row(self,suffix="a",period="once",version="v2"):
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-"+suffix,period,"subject-fixture-"+suffix,"proof-fixture-"+suffix,version))
    def test_consistent(self):
        self.row();self.db.commit();r=audit_fixture_store(self.db);self.assertEqual(r["state"],"fixture-shape-consistent");self.assertEqual(r["rows_scanned"],1);self.assertFalse(self.db.in_transaction)
    def test_unmatched_bad(self):
        self.row("a");self.row("b","invalid");self.db.commit();r=audit_fixture_store(self.db);self.assertEqual(r["state"],"review");self.assertEqual(r["malformed_rows"],1);self.assertNotIn("fixture-b",str(r))
    def test_legacy(self):
        self.row(version="v1");self.db.commit();self.assertEqual(audit_fixture_store(self.db)["legacy_rows"],1)
    def test_incomplete(self):
        self.row("a");self.row("b");self.db.commit();r=audit_fixture_store(self.db,max_rows=1);self.assertEqual(r["state"],"incomplete");self.assertEqual(r["rows_scanned"],1)
    def test_caller(self):
        self.row();r=audit_fixture_store(self.db);self.assertEqual(r["state"],"review");self.assertEqual(r["scope"],"caller-transaction");self.assertTrue(self.db.in_transaction);self.db.rollback()
    def test_invalid_limit_and_closed(self):
        self.assertEqual(audit_fixture_store(self.db,max_rows=True)["state"],"invalid-limit");self.db.close();self.assertEqual(audit_fixture_store(self.db)["state"],"unavailable")
if __name__=="__main__":unittest.main(verbosity=2)
