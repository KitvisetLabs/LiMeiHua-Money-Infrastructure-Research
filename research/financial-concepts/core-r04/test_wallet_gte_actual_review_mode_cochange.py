import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import TRACE,VALID
from wallet_gte_review_mode_pin import mode_pin,render_mode_pinned
from test_wallet_gte_sample_artifact_validity import scope
class GteActualReviewModeCochangeTests(unittest.TestCase):
    def test_actual_invalid_sample_cannot_switch_fixed_review(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        plan=[good,good+b" "]
        rows,d,r,v=scope(plan)
        fixed=mode_pin(VALID,r,v)
        actual=[]
        with TemporaryDirectory() as root:
            p=Path(root)/"fixture"
            for raw in plan:
                p.write_bytes(raw);actual.append(p.read_bytes())
        self.assertEqual(scope(actual),(rows,d,r,v))
        for locale in ("en","th"):
            def eval(mode,pin):
                return render_mode_pinned(actual,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,mode,pin,locale)
            hold=eval(VALID,fixed)
            self.assertEqual(hold["status"],"hold")
            self.assertEqual(eval(TRACE,fixed),hold)
            self.assertEqual(eval(TRACE,mode_pin(TRACE,r,v))["sample_review_scope"],TRACE)
