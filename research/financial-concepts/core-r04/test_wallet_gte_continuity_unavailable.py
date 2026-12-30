import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import TRACE,VALID
from wallet_gte_review_mode_pin import mode_pin
from wallet_gte_durable_mode_generation import declaration
from wallet_gte_continuity_unavailable import CURRENT,render_current
from test_wallet_gte_sample_artifact_validity import scope
class GteContinuityUnavailableTests(unittest.TestCase):
    def test_current_state_only_and_unsupported_continuity_hold(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good];rows,d,r,v=scope(raws)
        current=declaration(2,mode_pin(VALID,r,v));old=declaration(1,mode_pin(TRACE,r,v))
        fixed=sha256(current).hexdigest()
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            for locale in ("en","th"):
                def evaluate(s=CURRENT,e=CURRENT):
                    return render_current(path,2,fixed,raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,VALID,s,e,locale)
                path.write_bytes(current);before=evaluate()
                self.assertEqual(before["status"],"sequential-local-observations-match")
                self.assertFalse(before["continuity_verified"])
                path.write_bytes(old);hold=evaluate()
                self.assertEqual(hold["status"],"hold")
                path.write_bytes(current);self.assertEqual(evaluate(),before)
                self.assertEqual(evaluate("uninterrupted-history","uninterrupted-history"),hold)
                self.assertEqual(evaluate(None),hold)
