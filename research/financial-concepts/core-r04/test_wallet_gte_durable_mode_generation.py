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
class GteDurableModeGenerationTests(unittest.TestCase):
    def test_generation_and_mode_pinned_before_read(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good];rows,d,r,v=scope(raws)
        pin=mode_pin(VALID,r,v)
        planned=declaration(2,pin);fixed=sha256(planned).hexdigest()
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture";path.write_bytes(planned)
            for locale in ("en","th"):
                def eval(g=2,p=fixed,m=VALID):
                    return render_generated(path,g,p,raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,m,locale)
                self.assertEqual(eval()["sample_review_scope"],VALID)
                hold=eval(g=1)
                self.assertEqual(hold["status"],"hold")
                for alt in (declaration(1,pin),declaration(True,pin),planned+b" ",planned.replace(b'"generation":2',b'"generation":2,"generation":2')):
                    path.write_bytes(alt)
                    self.assertEqual(eval(),hold)
                    self.assertEqual(eval(p=sha256(alt).hexdigest()),hold)
                path.write_bytes(planned)
                self.assertEqual(eval(m=TRACE),hold)
