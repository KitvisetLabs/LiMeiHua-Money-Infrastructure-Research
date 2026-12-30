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
from wallet_gte_durable_mode_generation import declaration,render_generated
from test_wallet_gte_sample_artifact_validity import scope
class GteCurrentGenerationContinuityTests(unittest.TestCase):
    def test_fixed_complete_current_scope_not_uninterrupted_history(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good];rows,d,r,v=scope(raws)
        current=declaration(2,mode_pin(VALID,r,v))
        old=declaration(1,mode_pin(TRACE,r,v))
        fixed=sha256(current).hexdigest()
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            for locale in ("en","th"):
                def review():
                    return render_generated(path,2,fixed,raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,VALID,locale)
                path.write_bytes(current);before=review()
                self.assertEqual(before["sample_review_scope"],VALID)
                path.write_bytes(old);self.assertEqual(review()["status"],"hold")
                path.write_bytes(current);after=review()
                self.assertEqual(after,before)
                self.assertFalse(after["simultaneous_state_verified"])
