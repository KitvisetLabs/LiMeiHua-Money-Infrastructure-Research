import unittest,sqlite3
from datetime import date
from dataclasses import replace,FrozenInstanceError
from unittest.mock import patch
from trusted_fixture_policy import Policy,fingerprint,run
from proof_context_gate import Context,Evidence
from migration_period import create_v1,migrate_v1_to_v2

class PolicyTest(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:");self.addCleanup(self.db.close);create_v1(self.db);migrate_v1_to_v2(self.db)
        self.policy=Policy("campaign-fixture-a","v2","monthly",date(2026,12,1),date(2027,1,31),"fixture-network","synthetic","fixture-credential","fixture-action")
        self.digest=fingerprint(self.policy)
        ctx=Context("v2","fixture-network","synthetic","fixture-credential","fixture-action","2026-12","campaign-fixture-a")
        self.e=Evidence(ctx,"subject-fixture-a","proof-fixture-a",date(2026,12,31),"synthetic-asserted")
    def execute(self,**kw):
        p=dict(policy=self.policy,reviewed_fixture_digest=self.digest,assertions={"proof-fixture-a":self.e},proof_id="proof-fixture-a",
            day=date(2026,12,29),consent=True,provider_state="fixture-available",language="th")
        return run(self.db,**(p|kw))
    def test_immutable(self):
        with self.assertRaises(FrozenInstanceError):self.policy.cadence="daily"
    def test_fingerprint_stable(self):
        self.assertEqual(self.digest,fingerprint(replace(self.policy)))
    def test_changed_config(self):
        for field in ("cadence","action","campaign","network"):
            r=self.execute(policy=replace(self.policy,**{field:"wrong"}))
            self.assertEqual(r["state"],"policy-fingerprint-mismatch")
    def test_wrong_digest(self):
        self.assertEqual(self.execute(reviewed_fixture_digest="wrong")["state"],"policy-fingerprint-mismatch")
    def test_success_duplicate(self):
        self.assertEqual(self.execute()["state"],"reserved-fixture")
        self.assertEqual(self.execute()["state"],"duplicate")
    def test_db_failure_fail_uncertain(self):
        with patch("trusted_fixture_policy.evaluate",side_effect=sqlite3.OperationalError("injected")):
            r=self.execute()
        self.assertEqual(r["state"],"storage-uncertain")
        self.assertFalse(r["view"]["retry"]);self.assertTrue(r["reconcile_before_retry"])
        self.assertFalse(r["real_transaction_authorized"])
    def test_consent_first(self):
        self.assertEqual(self.execute(consent=False,reviewed_fixture_digest="bad")["state"],"no-consent")
    def test_window(self):
        self.assertEqual(self.execute(day=date(2027,2,1))["state"],"invalid-policy-or-window")
if __name__=="__main__":unittest.main()
