import unittest
from dataclasses import replace
from ubi_period_fixture import Request,classify
class UbiPeriodTests(unittest.TestCase):
    def setUp(self):
        self.r=Request("fixture","fixture-s","fixture-c","fixture-p","fixture-context-observed",True,("fixture-c","fixture-p"))
        self.key=("fixture-s","fixture-c","fixture-p")
    def test_baseline(self): self.assertEqual(classify(self.r,self.key,set()),"fixture-period-candidate")
    def test_unverified(self): self.assertEqual(classify(replace(self.r,context_state="client"),self.key,set()),"unverified")
    def test_withdrawal(self): self.assertEqual(classify(replace(self.r,consent=False),self.key,set()),"consent-required")
    def test_scope(self):
        self.assertEqual(classify(replace(self.r,recipient_scope=("fixture-c","fixture-other")),self.key,set()),"scope-mismatch")
    def test_duplicate(self):
        seen={self.key}; self.assertEqual(classify(self.r,self.key,seen),"fixture-period-already-observed"); self.assertEqual(seen,{self.key})
    def test_new_period(self):
        r=replace(self.r,period="fixture-p2",recipient_scope=("fixture-c","fixture-p2")); self.assertEqual(classify(r,("fixture-s","fixture-c","fixture-p2"),{self.key}),"fixture-period-candidate")
    def test_live(self): self.assertEqual(classify(replace(self.r,mode="live"),self.key,set()),"unsupported")
