import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_reconciliation import reconcile
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",language="th")
class ProvisionalEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
    def insert(self):
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(P[k] for k in ("campaign","period","subject","proof"))+("v2",))
    def test_rollback(self):
        self.insert();r=reconcile(self.db,**P);self.assertEqual(r["state"],"provisional-fixture");self.assertEqual(r["evidence_scope"],"caller-transaction");self.assertFalse(r["retry_authorized"]);self.db.rollback();self.assertEqual(reconcile(self.db,**P)["state"],"not-observed")
    def test_commit(self):
        self.insert();self.db.commit();r=reconcile(self.db,**P);self.assertEqual(r["state"],"observed-fixture");self.assertEqual(r["evidence_scope"],"owned-read-snapshot")
    def test_caller_empty(self):
        self.db.execute("BEGIN");r=reconcile(self.db,**P);self.assertEqual(r["state"],"not-observed");self.assertEqual(r["evidence_scope"],"caller-transaction");self.assertTrue(self.db.in_transaction)
    def test_language(self):
        self.insert();r=reconcile(self.db,**P);self.assertEqual(r["locale"],"th");self.assertIn("ธุรกรรม",r["message"]);self.assertFalse(r["real_transfer"])
    def test_existing_committed_in_caller_conservative(self):
        self.insert();self.db.commit();self.db.execute("BEGIN");self.assertEqual(reconcile(self.db,**P)["state"],"provisional-fixture")
if __name__=="__main__":unittest.main(verbosity=2)
