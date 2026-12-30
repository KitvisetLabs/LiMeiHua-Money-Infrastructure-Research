import unittest
import test_wallet_model_receiver_response_digest as fixture
from wallet_model_response_envelope import SCOPE
from wallet_model_baseline_digest import EXPECTED
from wallet_model_origin_admission import ORIGIN,admission
class OriginAdmissionTests(unittest.TestCase):
    def inputs(self):
        raw,m,d=fixture.ReceiverResponseDigestTests().inputs();return raw,SCOPE,m,EXPECTED,d
    def test_actual_host_fixture_only(self):
        x=admission(*self.inputs(),ORIGIN,ORIGIN);self.assertEqual(x["category"],"local-fixture-only");self.assertIs(x["local_fixture_admitted"],True)
        for k in ("model_executed","origin_authenticated","real_transfer","identity_verified"):self.assertIs(x[k],False)
    def test_missing_mismatch_and_cochange(self):
        ins=self.inputs()
        self.assertEqual(admission(*ins,None,ORIGIN)["category"],"unavailable")
        for bad in (ORIGIN.replace(b"host",b"model"),ORIGIN.replace(b"model-not-run",b"model-run"),bytearray(ORIGIN)):
            self.assertEqual(admission(*ins,bad,ORIGIN)["category"],"hold")
            self.assertEqual(admission(*ins,bad,bad)["category"],"hold")
    def test_actual_wrong_response_before_admission(self):
        raw,s,m,p,d=self.inputs()
        x=admission(raw+b" ",s,m,p,d,ORIGIN,ORIGIN);self.assertEqual(x["category"],"hold");self.assertIs(x["local_fixture_admitted"],False)
if __name__=="__main__":unittest.main()
