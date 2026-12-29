import unittest
from dataclasses import replace
from node_status_fixture import Observation,classify
class NodeStatusTests(unittest.TestCase):
    def setUp(self):
        self.a=Observation("fixture-a","fixture-node","fixture","independent-fixture","pending",1)
        self.b=replace(self.a,event="fixture-b",state="observed",seq=2)
    def check(self, obs, result):
        self.assertEqual(classify(obs,"fixture-node"),result)
    def test_stable_read(self):
        rows=(self.a,self.b); self.check(rows,"fixture-observed"); self.check(rows,"fixture-observed"); self.assertEqual(rows,(self.a,self.b))
    def test_empty_pending(self):
        self.check([],"unknown-review"); self.check([self.a],"fixture-pending")
    def test_unknown_after_observed(self):
        self.check([self.a,self.b,replace(self.b,event="fixture-c",state="unknown",seq=3)],"unknown-review")
    def test_scope_source(self):
        self.check([replace(self.a,scope="fixture-other")],"scope-mismatch"); self.check([replace(self.a,source="mock")],"unverified")
    def test_duplicate_gap(self):
        self.check([self.a,replace(self.b,event=self.a.event)],"conflicting-history")
        self.check([self.a,replace(self.b,seq=3)],"conflicting-history")
    def test_backward(self):
        self.check([self.a,self.b,replace(self.a,event="fixture-c",seq=3)],"conflicting-history")
    def test_unsupported_unknown_status(self):
        self.check([replace(self.a,mode="live")],"unsupported"); self.check([replace(self.a,state="completed")],"invalid-status")
