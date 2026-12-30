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
class GteDurableReviewModeTests(unittest.TestCase):
    def test_reopen_independently_pinned_declaration(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good];rows,d,r,v=scope(raws)
        declaration=mode_pin(VALID,r,v).encode("ascii")
        fixed=sha256(declaration).hexdigest()
        with TemporaryDirectory() as root:
            path=Path(root)/"local-mode";path.write_bytes(declaration)
            for locale in ("en","th"):
                def review(mode=VALID,pin=fixed):
                    return render_durable(path,pin,raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,mode,locale)
                self.assertEqual(review()["sample_review_scope"],VALID)
                path.unlink();hold=review()
                self.assertEqual(hold["status"],"hold")
                for altered in (declaration+b" ",b"g"*64,mode_pin(TRACE,r,v).encode("ascii")):
                    path.write_bytes(altered)
                    self.assertEqual(review(),hold)
                self.assertEqual(review(TRACE),hold)
                path.write_bytes(declaration)
