import sqlite3,tempfile,os,unittest
from unittest.mock import patch
import fixture_reconciliation
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
from fixture_reconciliation import reconcile
PARAMS=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",language="en")
class SnapshotConditionTests(unittest.TestCase):
    def setup_db(self,db):
        create_v1(db);migrate_v1_to_v2(db)
    def insert(self,db):
        db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(PARAMS[k] for k in ("campaign","period","subject","proof"))+("v2",))
    def test_owned_transaction_released(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close);self.setup_db(db)
        self.assertEqual(reconcile(db,**PARAMS)["state"],"not-observed");self.assertFalse(db.in_transaction)
    def test_caller_uncommitted_preserved(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close);self.setup_db(db);self.insert(db)
        self.assertEqual(reconcile(db,**PARAMS)["state"],"provisional-fixture");self.assertTrue(db.in_transaction)
        db.rollback();self.assertEqual(reconcile(db,**PARAMS)["state"],"not-observed")
    def test_query_only(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close);self.setup_db(db)
        db.execute("PRAGMA query_only=ON")
        self.assertEqual(reconcile(db,**PARAMS)["state"],"not-observed");self.assertFalse(db.in_transaction)
    def test_invalid_schema_released(self):
        db=sqlite3.connect(":memory:");self.addCleanup(db.close);self.setup_db(db);db.execute("PRAGMA user_version=3")
        self.assertEqual(reconcile(db,**PARAMS)["state"],"unavailable");self.assertFalse(db.in_transaction)
    def test_file_wal_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            path=os.path.join(d,"fixture.db");a=sqlite3.connect(path,timeout=0);b=sqlite3.connect(path,timeout=0)
            try:
                self.assertEqual(a.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal");self.setup_db(a)
                def guard(db,version):
                    result=schema_valid(db,version);self.insert(b);b.commit();return result
                with patch.object(fixture_reconciliation,"schema_valid",side_effect=guard):
                    self.assertEqual(reconcile(a,**PARAMS)["state"],"not-observed")
                self.assertEqual(reconcile(a,**PARAMS)["state"],"observed-fixture")
            finally:a.close();b.close()
if __name__=="__main__":unittest.main(verbosity=2)
