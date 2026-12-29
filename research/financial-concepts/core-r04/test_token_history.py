import unittest
from dataclasses import replace
from token_fixture import TokenIntent,TokenFixtureEvidence
from token_history import ObservationHistory
class HistoryTests(unittest.TestCase):
    def setUp(self):
        self.i=TokenIntent("request-fixture-1","issuer-fixture-1","asset-fixture-1",100,2,"fixture-network")
        self.e=TokenFixtureEvidence(*self.i.__dict__.values(),"pending","synthetic-asserted",0)
        self.h=ObservationHistory(self.i)
    def add(self,n,stage,**kw):
        return self.h.observe(n,replace(self.e,stage=stage,confirmations=1 if stage=="included" else 0),**({"provider_available":True}|kw))
    def progress(self):
        self.add(1,"pending");self.add(2,"broadcast");self.add(3,"included")
    def test_cannot_skip(self):
        self.assertEqual(self.add(1,"included"),"transition-or-evidence-rejected")
        self.assertEqual(self.h.last_sequence,0)
    def test_valid_progress(self):
        self.progress();self.assertTrue(self.h.view()["fixture_inclusion_current"])
    def test_reorg_revokes_fixture(self):
        self.progress();self.assertEqual(self.add(4,"reorged"),"fixture-reorged")
        self.assertFalse(self.h.view()["fixture_inclusion_current"])
        self.assertFalse(self.h.view()["resubmission_authorized"])
    def test_duplicate_conflict(self):
        self.add(1,"pending");self.assertEqual(self.add(1,"pending"),"duplicate")
        self.assertEqual(self.add(1,"broadcast"),"sequence-conflict")
        self.assertEqual(self.h.last_sequence,1)
    def test_gap(self):
        self.add(1,"pending");self.assertEqual(self.add(3,"broadcast"),"sequence-gap-or-stale")
    def test_unavailable_no_change(self):
        self.add(1,"pending");self.assertEqual(self.add(2,"broadcast",provider_available=False),"transition-or-evidence-rejected")
        self.assertEqual(self.h.last_sequence,1)
    def test_reorg_cannot_reinclude_direct(self):
        self.progress();self.add(4,"reorged");self.assertEqual(self.add(5,"included"),"transition-or-evidence-rejected")
        self.assertEqual(self.h.last_sequence,4)
    def test_never_actual_chain(self):
        self.progress();r=self.h.view();self.assertFalse(r["actual_asset_issued"]);self.assertFalse(r["actual_chain_verified"])
if __name__=="__main__":unittest.main()
