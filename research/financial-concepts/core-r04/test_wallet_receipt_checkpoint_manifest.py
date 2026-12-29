import unittest
from wallet_receipt_fixture import Receipt
from wallet_receipt_checkpoint_manifest import manifest_panel
class ManifestTests(unittest.TestCase):
    def setUp(self):
        self.r=Receipt("fixture","fixture-wallet","fixture-event","TEST",5,"independent-fixture","observed","fixture-context")
        self.h=[(1,"fixture-wallet","TEST","fixture-context","fixture-old")]
        self.m=("lmh-checkpoint-fixture",1,"fixture-review-a",3,10,20,"f1714f275e8ded25e2f57320538b1e69007c56b50b2cc1d500be4e002a4373ef","0817d404501cd1572d59275e7cec79fd87654520d4d9147b75f6a18e7674588b")
    def panel(self,m=None,t=15):
        return manifest_panel(self.r,self.h,2,coverage="synthetic-complete",manifest=self.m if m is None else m,observed_tick=t,locale="en")
    def changed(self,i,v):
        m=list(self.m);m[i]=v;return tuple(m)
    def test_positive(self):
        a=self.panel();self.assertEqual(a["category"],"review");self.assertFalse(a["real_transfer"])
    def test_domain_version(self):
        for i,v in [(0,"other"),(1,True),(1,2)]:self.assertEqual(self.panel(self.changed(i,v))["category"],"hold")
    def test_horizon_co_rollback(self):
        m=list(self.m);m[3:6]=[2,0,9];self.assertEqual(self.panel(tuple(m),5)["category"],"hold")
    def test_commitment_binding(self):
        for i in (6,7):self.assertEqual(self.panel(self.changed(i,"0"*64))["category"],"hold")
    def test_neutral(self):
        self.assertEqual(self.panel(t=21),self.panel(self.changed(2,"unknown")))
    def test_schema(self):
        self.assertEqual(self.panel(list(self.m))["category"],"hold")
if __name__=="__main__":unittest.main()
