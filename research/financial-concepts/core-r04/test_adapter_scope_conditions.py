import sqlite3,unittest
from migration_period import create_v1,migrate_v1_to_v2
from fixture_reconciliation import reconcile
from nine_lane_status_view import render_claim_evidence
P=dict(campaign="campaign-fixture-a",period="once",subject="subject-fixture-a",proof="proof-fixture-a",language="th")
class AdapterScopeTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.db.execute("INSERT INTO fixture_claims VALUES(?,?,?,?,?)",tuple(P[k] for k in ("campaign","period","subject","proof"))+("v2",))
    def evidence(self):return reconcile(self.db,**P)
    def test_scope_propagated(self):
        v=render_claim_evidence("08",self.evidence(),"th");self.assertEqual(v["evidence_scope"],"caller-transaction");self.assertEqual(v["category"],"review")
        self.db.commit();v=render_claim_evidence("08",self.evidence(),"en");self.assertEqual(v["evidence_scope"],"owned-read-snapshot");self.assertFalse(v["actual_authorized"])
    def test_unknown_scope(self):
        e=self.evidence();e["evidence_scope"]="live-confirmed"
        self.assertEqual(render_claim_evidence("08",e,"en")["category"],"unknown")
    def test_missing_exit(self):
        e=self.evidence();del e["can_exit"];self.assertEqual(render_claim_evidence("05",e,"en")["category"],"unknown")
    def test_malformed_state(self):
        e=self.evidence();e["state"]={"state":"observed-fixture"};self.assertEqual(render_claim_evidence("08",e,"en")["category"],"unknown")
    def test_no_scope(self):
        e=self.evidence();e["evidence_scope"]="unavailable";self.assertEqual(render_claim_evidence("08",e,"en")["category"],"unknown")
    def test_actual_unavailable(self):
        self.db.close();v=render_claim_evidence("05",self.evidence(),"th");self.assertEqual(v["category"],"review");self.assertEqual(v["evidence_scope"],"unavailable");self.assertTrue(v["can_exit"])
if __name__=="__main__":unittest.main(verbosity=2)
