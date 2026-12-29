import unittest
from dataclasses import replace
from plugin_adapter_fixture import PluginPolicy,AdapterEvidence,classify
class PluginTests(unittest.TestCase):
    def setUp(self):
        self.p=PluginPolicy("offline-adapter-fixture",True,True)
        self.e=AdapterEvidence("independent-fixture","request-fixture-1","inclusion-asserted",True)
    def check(self,p=None,e=None,available=True,expected="request-fixture-1"):
        return classify(self.p if p is None else p,self.e if e is None else e,expected_request=expected,adapter_available=available)
    def test_access_conditions(self):
        for field in ("capability_fixture","request_integrity_fixture"):
            self.assertEqual(self.check(p=replace(self.p,**{field:False}))["state"],"fixture-access-denied")
    def test_unavailable_no_fallback(self):
        self.assertEqual(self.check(available=False)["state"],"adapter-unavailable")
    def test_demo_separate(self):
        self.assertEqual(self.check(p=replace(self.p,mode="demo"),available=False)["state"],"explicit-demo-only")
    def test_unsupported_live(self):
        self.assertEqual(self.check(p=replace(self.p,mode="production"))["state"],"unsupported-mode")
    def test_simulated_response_not_evidence(self):
        self.assertEqual(self.check(e=replace(self.e,source="simulator-success"))["state"],"unverified-fixture")
    def test_scope_and_assertion(self):
        for e in (replace(self.e,request_id="wrong"),replace(self.e,asserted=False)):
            self.assertEqual(self.check(e=e)["state"],"unverified-fixture")
    def test_status_separation(self):
        for stage in ("pending","broadcast","inclusion-asserted"):
            r=self.check(e=replace(self.e,state=stage));self.assertEqual(r["state"],"fixture-"+stage)
            self.assertFalse(r["actual_asset_confirmed"]);self.assertFalse(r["actual_api_called"])
    def test_generic_success_not_stage(self):
        self.assertEqual(self.check(e=replace(self.e,state="success"))["state"],"unverified-state")
if __name__=="__main__":unittest.main()
