import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_store_audit import audit_fixture_store
from cross_evidence_review import compare_review
class CrossReviewTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",("campaign-fixture-a","once","subject-fixture-a","proof-fixture-a","v2"));self.db.commit()
        self.ledger={"context":"fixture-review-a","audit":audit_fixture_store(self.db)}
        self.peer={"context":"fixture-review-a","state":"review_only","synthetic_only":True,"authenticated":False}
    def run_case(self):return compare_review(self.ledger,self.peer,expected_context="fixture-review-a")
    def test_comparative_only(self):
        out=self.run_case();self.assertEqual(out["state"],"comparative-review-only")
        self.assertTrue(all(out[k] is False for k in ("real_transfer","identity_verified","retry_authorized","peer_authenticated")))
    def test_wrong_context_each_side(self):
        self.peer["context"]="fixture-review-b";self.assertEqual(self.run_case()["state"],"hold")
        self.peer["context"]="fixture-review-a";self.ledger["context"]="fixture-review-b";self.assertEqual(self.run_case()["state"],"hold")
    def test_peer_hold(self):
        self.peer["state"]="hold";self.assertEqual(self.run_case()["state"],"hold")
    def test_no_claimed_auth_or_raw_input(self):
        self.peer["authenticated"]=True;self.assertEqual(self.run_case()["state"],"hold")
        self.peer["authenticated"]=False;self.peer["raw"]="x";self.assertEqual(self.run_case()["state"],"hold")
    def test_ledger_empty_or_forged(self):
        self.db.execute("DELETE FROM fixture_claims");self.db.commit();self.ledger["audit"]=audit_fixture_store(self.db);self.assertEqual(self.run_case()["state"],"hold")
        self.ledger["audit"]["retry_authorized"]=True;self.assertEqual(self.run_case()["state"],"hold")
if __name__=="__main__":unittest.main()
