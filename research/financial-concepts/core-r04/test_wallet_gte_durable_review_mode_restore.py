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
from wallet_gte_durable_review_mode import render_durable
from test_wallet_gte_sample_artifact_validity import scope
class GteDurableReviewModeRestoreTests(unittest.TestCase):
    def test_actual_earlier_restore_fixed_current_hash_holds(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good];rows,d,r,v=scope(raws)
        earlier=mode_pin(TRACE,r,v).encode("ascii")
        later=mode_pin(VALID,r,v).encode("ascii")
        fixed=sha256(later).hexdigest()
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture";path.write_bytes(earlier)
            old=path.read_bytes()
            path.write_bytes(later)
            for locale in ("en","th"):
                def review(mode,pin):
                    return render_durable(path,pin,raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,mode,locale)
                self.assertEqual(review(VALID,fixed)["sample_review_scope"],VALID)
                path.write_bytes(old)
                hold=review(TRACE,fixed)
                self.assertEqual(hold["status"],"hold")
                self.assertEqual(review(VALID,fixed),hold)
                self.assertEqual(review(TRACE,sha256(old).hexdigest())["sample_review_scope"],TRACE)
                path.write_bytes(later)
