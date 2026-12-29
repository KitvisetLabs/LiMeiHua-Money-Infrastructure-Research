import os,sqlite3,tempfile,unittest
from unittest.mock import patch
import fixture_store_audit
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
from fixture_store_audit import audit_fixture_store
def setup(db):
    create_v1(db);migrate_v1_to_v2(db)
def insert(db):
    db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-a","once","subject-fixture-a","proof-fixture-a","v2"));db.commit()
class StoreSnapshotTests(unittest.TestCase):
    def test_empty(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close);setup(db);r=audit_fixture_store(db);self.assertEqual(r["state"],"empty-fixture-store");self.assertEqual(r["rows_scanned"],0)
    def test_empty_caller(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close);setup(db);db.execute("BEGIN")
        self.assertEqual(audit_fixture_store(db)["state"],"review");self.assertTrue(db.in_transaction)
    def test_owned_query_only(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close);setup(db);db.execute("PRAGMA query_only=ON")
        self.assertEqual(audit_fixture_store(db)["state"],"empty-fixture-store");self.assertFalse(db.in_transaction)
    def test_file_wal_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,"fixture.db");a=sqlite3.connect(p,timeout=0);b=sqlite3.connect(p,timeout=0)
            try:
                self.assertEqual(a.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal");setup(a)
                def guard(db,version):
                    result=schema_valid(db,version);insert(b);return result
                with patch.object(fixture_store_audit,"schema_valid",side_effect=guard):
                    self.assertEqual(audit_fixture_store(a)["state"],"empty-fixture-store")
                self.assertEqual(audit_fixture_store(a)["state"],"fixture-shape-consistent")
            finally:a.close();b.close()
if __name__=="__main__":unittest.main(verbosity=2)
