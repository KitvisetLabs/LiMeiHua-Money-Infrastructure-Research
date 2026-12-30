import unittest
import test_wallet_model_admission_record as fixture
from wallet_model_preflight_evidence import FIELDS,SYNTHETIC,preflight
class PreflightEvidenceTests(unittest.TestCase):
    def inputs(self):
        r,d=fixture.AdmissionRecordTests().actual();return r,d,SYNTHETIC,{k:True for k in FIELDS}
    def test_actual_local_record_and_complete_mock_evidence(self):
        x=preflight(*self.inputs());self.assertEqual(x["category"],"synthetic-preflight-only");self.assertIs(x["fixture_preflight_complete"],True)
        for k in ("actual_model_run_eligible","model_executed","real_transfer","identity_verified"):self.assertIs(x[k],False)
    def test_each_evidence_missing_wrong_or_numeric(self):
        r,d,s,e=self.inputs()
        for k in FIELDS:
            for bad in (False,1,None):
                self.assertEqual(preflight(r,d,s,dict(e,**{k:bad}))["category"],"hold")
            missing=dict(e);del missing[k];self.assertEqual(preflight(r,d,s,missing)["category"],"hold")
    def test_wrong_scope_or_record(self):
        r,d,s,e=self.inputs()
        self.assertEqual(preflight(r,d,s,None)["category"],"unavailable")
        self.assertEqual(preflight(r,d,s.replace(b"synthetic",b"actual"),e)["category"],"hold")
        self.assertEqual(preflight(r+b" ",d,s,e)["category"],"hold")
if __name__=="__main__":unittest.main()
