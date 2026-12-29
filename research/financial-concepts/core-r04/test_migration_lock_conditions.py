import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2,schema_valid
class LockConditionTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db)
    def test_lock_before_read(self):
        log=[];self.db.set_trace_callback(log.append);migrate_v1_to_v2(self.db)
        self.assertEqual(log[0],"BEGIN IMMEDIATE");self.assertTrue(schema_valid(self.db,2))
    def test_invalid_releases(self):
        self.db.execute("PRAGMA user_version=3")
        with self.assertRaises(ValueError):migrate_v1_to_v2(self.db)
        self.assertFalse(self.db.in_transaction)
    def test_fault_releases(self):
        with self.assertRaises(RuntimeError):migrate_v1_to_v2(self.db,fault=True)
        self.assertFalse(self.db.in_transaction);self.assertTrue(schema_valid(self.db,1))
    def test_malformed_releases(self):
        self.db.execute("DROP TABLE fixture_claims")
        with self.assertRaises(ValueError):migrate_v1_to_v2(self.db)
        self.assertFalse(self.db.in_transaction)
    def test_caller_transaction_not_rolled_back(self):
        self.db.execute("INSERT INTO fixture_claims VALUES('a','b','c','d')")
        with self.assertRaises(sqlite3.OperationalError):migrate_v1_to_v2(self.db)
        self.assertTrue(self.db.in_transaction);self.assertEqual(self.db.execute("SELECT count(*) FROM fixture_claims").fetchone()[0],1)
if __name__=="__main__":unittest.main(verbosity=2)
