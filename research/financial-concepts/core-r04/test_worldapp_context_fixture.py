import unittest
from dataclasses import replace
from worldapp_context_fixture import Context,classify
class WorldAppContextTests(unittest.TestCase):
    def setUp(self):
        self.c=Context("fixture","fixture-a","wallet-read","independent-fixture","observed",1,10,True)
    def cstate(self,c=None,now=5): return classify(c or self.c,"fixture-a","wallet-read",now)
    def test_baseline(self): self.assertEqual(self.cstate(),"fixture-context-observed")
    def test_scope_subject(self):
        for k,v in [("scope","other"),("subject","fixture-b")]: self.assertEqual(self.cstate(replace(self.c,**{k:v})),"scope-mismatch")
    def test_consent(self): self.assertEqual(self.cstate(replace(self.c,consent=False)),"consent-required")
    def test_claim_only(self): self.assertEqual(self.cstate(replace(self.c,provider="client")),"unverified")
    def test_provider(self):
        self.assertEqual(self.cstate(replace(self.c,proof_state="unavailable")),"provider-unavailable")
        self.assertEqual(self.cstate(replace(self.c,proof_state="unknown")),"unverified")
    def test_time_bounds(self):
        for n in [0,10,True]: self.assertEqual(self.cstate(now=n),"time-invalid")
    def test_live(self): self.assertEqual(self.cstate(replace(self.c,mode="live")),"unsupported")
