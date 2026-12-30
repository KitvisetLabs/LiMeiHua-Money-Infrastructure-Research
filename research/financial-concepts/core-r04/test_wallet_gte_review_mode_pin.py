import unittest
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import TRACE,VALID
from wallet_gte_review_mode_pin import mode_pin,render_mode_pinned
from test_wallet_gte_sample_artifact_validity import scope
class GteReviewModePinTests(unittest.TestCase):
    def test_independent_mode_pin_holds_switch(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good]
        rows,d,r,v=scope(raws)
        fixed=mode_pin(VALID,r,v)
        for locale in ("en","th"):
            def eval(mode,pin,receiver=r,validity=v):
                return render_mode_pinned(raws,rows,SCOPE,2,d,PURPOSE,VERSION,receiver,VALIDITY_SCOPE,validity,mode,pin,locale)
            self.assertEqual(eval(VALID,fixed)["sample_review_scope"],VALID)
            hold=eval(TRACE,fixed)
            self.assertEqual(hold["status"],"hold")
            self.assertEqual(eval(VALID,"0"*64),hold)
            self.assertEqual(eval(VALID,fixed,validity="0"*64),hold)
            self.assertEqual(eval("complete-history",mode_pin("complete-history",r,v)),hold)
            self.assertEqual(eval(TRACE,mode_pin(TRACE,r,v))["sample_review_scope"],TRACE)
