import datetime as dt
from dataclasses import replace
import tempfile
import unittest
from pathlib import Path
from proof_context_gate import Context, Evidence, FixtureGate

class TestContextGate(unittest.TestCase):
    def setUp(self):
        self.ctx = Context("v1","fixture-network","synthetic","fixture-credential","fixture-action","2026-12","fixture-campaign")
        self.day = dt.date(2026,12,29)
        self.e = Evidence(self.ctx,"subject-fixture-1","proof-fixture-1",self.day,"synthetic-asserted")
    def gate(self, evidence=None, path=":memory:"):
        values = {"proof-fixture-1": self.e} if evidence is None else evidence
        g = FixtureGate(self.ctx,values,path)
        self.addCleanup(g.close)
        return g
    def reserve(self,g,**kwargs):
        return g.reserve("proof-fixture-1",self.day,**({"consent":True,"provider_state":"fixture-available"}|kwargs))
    def test_wrong_every_context(self):
        for field in self.ctx.__dataclass_fields__:
            with self.subTest(field=field):
                g=self.gate({"proof-fixture-1":replace(self.e,context=replace(self.ctx,**{field:"wrong"}))})
                self.assertEqual(self.reserve(g),"context-or-expiry")
                self.assertEqual(g.count(),0)
    def test_expired(self):
        g=self.gate({"proof-fixture-1":replace(self.e,expires=self.day-dt.timedelta(days=1))})
        self.assertEqual(self.reserve(g),"context-or-expiry")
    def test_unavailable(self):
        g=self.gate()
        self.assertEqual(self.reserve(g,provider_state="unavailable"),"evidence-unavailable")
        self.assertEqual(g.count(),0)
    def test_declined(self):
        g=self.gate()
        self.assertEqual(self.reserve(g,consent=False),"no-consent")
        self.assertEqual(g.count(),0)
    def test_missing_and_unverified(self):
        for payload in ({},{"proof-fixture-1":replace(self.e,assertion="unverified")}):
            g=self.gate(payload)
            self.assertEqual(self.reserve(g),"unverified")
    def test_malformed_fixture(self):
        g=self.gate({"proof-fixture-1":replace(self.e,subject_fixture=None)})
        self.assertEqual(self.reserve(g),"unverified")
    def test_replay(self):
        g=self.gate()
        self.assertEqual(self.reserve(g),"reserved-fixture")
        self.assertEqual(self.reserve(g),"duplicate")
        self.assertEqual(g.count(),1)
    def test_subject_duplicate_different_proof(self):
        second=replace(self.e,proof_fixture="proof-fixture-2")
        g=self.gate({"proof-fixture-1":self.e,"proof-fixture-2":second})
        self.assertEqual(self.reserve(g),"reserved-fixture")
        self.assertEqual(g.reserve("proof-fixture-2",self.day,consent=True,provider_state="fixture-available"),"duplicate")
    def test_reject_real_environment(self):
        with self.assertRaises(ValueError):
            FixtureGate(replace(self.ctx,environment="production"),{})
    def test_disk_reopen(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"fixture.sqlite")
            a=FixtureGate(self.ctx,{"proof-fixture-1":self.e},path)
            try:self.assertEqual(self.reserve(a),"reserved-fixture")
            finally:a.close()
            b=FixtureGate(self.ctx,{"proof-fixture-1":self.e},path)
            try:self.assertEqual(self.reserve(b),"duplicate")
            finally:b.close()
if __name__=="__main__":unittest.main()
