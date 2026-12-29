import sqlite3,unittest
from datetime import date
from dataclasses import replace
from proof_context_gate import Context,Evidence
from migration_period import create_v1,migrate_v1_to_v2
from fixture_flow import evaluate

class TestFlow(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close)
        create_v1(self.db);migrate_v1_to_v2(self.db)
        self.ctx=Context("v2","fixture-network","synthetic","fixture-credential","fixture-action","2026-12","campaign-fixture-1")
        self.ev=Evidence(self.ctx,"subject-fixture-1","proof-fixture-1",date(2026,12,31),"synthetic-asserted")
    def run_flow(self,**kw):
        p=dict(expected=self.ctx,assertions={"proof-fixture-1":self.ev},proof_id="proof-fixture-1",day=date(2026,12,29),cadence="monthly",
            start=date(2026,12,1),end=date(2027,1,31),consent=True,provider_state="fixture-available",language="th")
        return evaluate(self.db,**(p|kw))
    def count(self):return self.db.execute("SELECT count(*) FROM fixture_claims").fetchone()[0]
    def test_refusal_no_mutation(self):
        self.assertEqual(self.run_flow(consent=False)["state"],"no-consent")
        self.assertEqual(self.count(),0)
    def test_provider_failure_retryable(self):
        r=self.run_flow(provider_state="unavailable")
        self.assertEqual(r["state"],"evidence-unavailable");self.assertTrue(r["view"]["retry"]);self.assertEqual(self.count(),0)
    def test_missing_assertion_no_mutation(self):
        self.assertEqual(self.run_flow(assertions={})["state"],"unverified")
        self.assertEqual(self.count(),0)
    def test_wrong_scope_no_mutation(self):
        wrong=replace(self.ev,context=replace(self.ctx,action="other"))
        self.assertEqual(self.run_flow(assertions={"proof-fixture-1":wrong})["state"],"context-or-expiry")
        self.assertEqual(self.count(),0)
    def test_wrong_period_policy(self):
        self.assertEqual(self.run_flow(day=date(2027,1,1))["state"],"period-policy-mismatch")
        self.assertEqual(self.count(),0)
    def test_production_rejected(self):
        self.assertEqual(self.run_flow(expected=replace(self.ctx,environment="production"))["state"],"unsupported-policy")
        self.assertEqual(self.count(),0)
    def test_success_duplicate_no_transfer(self):
        first=self.run_flow();second=self.run_flow()
        self.assertEqual(first["state"],"reserved-fixture");self.assertEqual(second["state"],"duplicate")
        self.assertEqual(self.count(),1)
        for r in (first,second):
            self.assertFalse(r["actual_identity_verified"]);self.assertFalse(r["real_transaction_authorized"])
            self.assertFalse(r["view"]["real_transfer"]);self.assertTrue(r["view"]["can_exit"])
    def test_fallback_visible(self):
        r=self.run_flow(language="ja")
        self.assertTrue(r["view"]["fallback"]);self.assertEqual(r["view"]["locale"],"en")
    def test_version_unavailable_no_mutation(self):
        self.db.execute("PRAGMA user_version=1")
        r=self.run_flow()
        self.assertEqual(r["state"],"schema-unavailable");self.assertEqual(self.count(),0)
if __name__=="__main__":unittest.main()
