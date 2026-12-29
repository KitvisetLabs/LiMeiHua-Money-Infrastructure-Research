import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
from fixture_store_audit import audit_fixture_store
class MainSchemaTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);self.db.execute("ATTACH DATABASE ':memory:' AS other")
    def attached(self):
        self.db.execute("CREATE TABLE other.fixture_claims(campaign TEXT NOT NULL,period TEXT NOT NULL,subject TEXT NOT NULL,proof TEXT NOT NULL UNIQUE,context_version TEXT NOT NULL,PRIMARY KEY(campaign,period,subject))")
        self.db.execute("PRAGMA other.user_version=2");self.db.commit()
    def test_attached_only_never_current(self):
        self.attached();self.db.execute("PRAGMA main.user_version=2")
        self.assertFalse(schema_valid(self.db,2));self.assertEqual(audit_fixture_store(self.db)["state"],"schema-unavailable")
    def test_main_and_attached_distinct(self):
        self.attached();create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO other.fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-a","once","subject-fixture-a","proof-fixture-a","v2"));self.db.commit()
        self.assertTrue(schema_valid(self.db,2));self.assertEqual(audit_fixture_store(self.db)["state"],"empty-fixture-store")
    def test_attached_version_not_main(self):
        self.attached();create_v1(self.db);self.assertFalse(schema_valid(self.db,2));self.assertTrue(schema_valid(self.db,1))
    def test_main_view_reject(self):
        self.attached();self.db.execute("CREATE VIEW main.fixture_claims AS SELECT 1");self.db.execute("PRAGMA main.user_version=2");self.assertFalse(schema_valid(self.db,2))
    def test_main_missing_migration(self):
        self.attached();self.db.execute("PRAGMA main.user_version=1")
        with self.assertRaises(ValueError):migrate_v1_to_v2(self.db)
        self.assertEqual(self.db.execute("PRAGMA other.user_version").fetchone()[0],2)
if __name__=="__main__":unittest.main()
