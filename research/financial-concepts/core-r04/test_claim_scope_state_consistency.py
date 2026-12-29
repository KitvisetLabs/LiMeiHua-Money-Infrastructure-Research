import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_reconciliation import reconcile
from nine_lane_status_view import render_claim_evidence
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",language="en")
class ClaimConsistencyTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(P[k] for k in ("campaign","period","subject","proof"))+("v2",))
    def view(self,e):return render_claim_evidence("08",e,"en")
    def test_actual_provisional(self):self.assertEqual(self.view(reconcile(self.db,**P))["claim_state"],"provisional-fixture")
    def test_impossible_provisional(self):
        e=reconcile(self.db,**P);e["evidence_scope"]="owned-read-snapshot";v=self.view(e);self.assertEqual(v["category"],"unknown");self.assertIsNone(v["claim_state"])
    def test_invalid_context_scope(self):
        e=reconcile(self.db,**(P|{"campaign":"bad"}));self.assertEqual(self.view(e)["claim_state"],"invalid-context")
        e["evidence_scope"]="owned-read-snapshot";self.assertIsNone(self.view(e)["claim_state"])
    def test_malformed_schema_still_review(self):
        self.db.rollback();self.db.execute("PRAGMA user_version=3");v=self.view(reconcile(self.db,**P));self.assertEqual(v["claim_state"],"unavailable")
    def test_unknown_state(self):
        e=reconcile(self.db,**P);e["state"]="settled";self.assertEqual(self.view(e)["category"],"unknown")
    def test_no_action(self):
        e=reconcile(self.db,**P);e["evidence_scope"]="owned-read-snapshot";v=self.view(e);self.assertFalse(v["actual_authorized"]);self.assertFalse(v["can_retry"])
if __name__=="__main__":unittest.main(verbosity=2)
