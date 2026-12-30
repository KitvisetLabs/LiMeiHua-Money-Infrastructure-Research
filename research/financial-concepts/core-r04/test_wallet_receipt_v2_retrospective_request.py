import tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from test_wallet_receipt_v2_rechecked_capture import V2RecheckTests
from test_wallet_receipt_v2_paired_content import PIN
from test_wallet_receipt_v2_public_observation_pair import FIRST,SECOND
from test_wallet_receipt_v2_distinct_capture import SCOPE as CAPTURE
from wallet_receipt_v2_retrospective_request import retrospective_request
SCOPE=b'["lmh-v2-presentation-request",2,"previous-local-samples-only"]'
class V2RetrospectiveRequestTests(unittest.TestCase):
    def call(self,p,a,s):
        return retrospective_request(p,a,presentation_bytes=s,scope_bytes=CAPTURE,previous=FIRST,current=SECOND,content_bytes=PIN)
    def test_actual_past_scope(self):
        with tempfile.TemporaryDirectory() as d:
            p,a=Path(d)/"p.sqlite",Path(d)/"a.sqlite";V2RecheckTests().make(p,a)
            x=self.call(p,a,SCOPE)
            self.assertEqual(x["category"],"past-local-only");self.assertFalse(x["current_state_verified"])
    def test_current_or_missing_scope_no_read(self):
        with patch("wallet_receipt_v2_retrospective_request.retrospective_public") as m:
            for s,cat in [(None,"unavailable"),(SCOPE.replace(b"previous-local-samples-only",b"current-state"),"hold"),(bytearray(SCOPE),"hold")]:
                x=self.call(None,None,s);self.assertEqual(x["category"],cat);self.assertFalse(x["current_state_verified"])
            m.assert_not_called()
if __name__=="__main__":unittest.main()
