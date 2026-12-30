import json,unittest
import test_wallet_model_actual_fixture_output as fixture
from wallet_model_response_envelope import SCOPE,evaluate_envelope
class ResponseEnvelopeTests(unittest.TestCase):
    def actual(self):
        return dict(version=1,purpose="synthetic-offline-only",rows=fixture.ActualFixtureOutputTests().emit())
    def encode(self,x):return json.dumps(x,separators=(",",":")).encode()
    def test_actual_independently_requested_scope(self):
        raw=self.encode(self.actual());self.assertTrue(evaluate_envelope(raw,SCOPE))
        for bad in (None,bytearray(SCOPE),SCOPE.replace(b"offline",b"online"),SCOPE.replace(b",1,",b",2,")):
            self.assertFalse(evaluate_envelope(raw,bad))
    def test_response_version_and_purpose(self):
        x=self.actual()
        for bad in (True,2,"1",None):
            self.assertFalse(evaluate_envelope(self.encode(dict(x,version=bad)),SCOPE))
        self.assertFalse(evaluate_envelope(self.encode(dict(x,purpose="live")),SCOPE))
        self.assertFalse(evaluate_envelope(self.encode(dict(x,authority=False)),SCOPE))
    def test_outer_duplicate_and_inner_mutation(self):
        x=self.actual();raw=self.encode(x)
        self.assertFalse(evaluate_envelope(raw.replace(b'"version":1',b'"version":2,"version":1',1),SCOPE))
        x["rows"][0]["credit_authorized"]=True
        self.assertFalse(evaluate_envelope(self.encode(x),SCOPE))
if __name__=="__main__":unittest.main()
