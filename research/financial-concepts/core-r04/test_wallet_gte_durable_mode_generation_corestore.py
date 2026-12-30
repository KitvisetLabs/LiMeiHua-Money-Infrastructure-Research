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
class GteDurableModeGenerationCorestoreTests(unittest.TestCase):
    def test_actual_generation_mode_restore_fixed_later_holds(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good];rows,d,r,v=scope(raws)
        old=declaration(1,mode_pin(TRACE,r,v));new=declaration(2,mode_pin(VALID,r,v))
        fixed=sha256(new).hexdigest()
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture";path.write_bytes(old);saved=path.read_bytes();path.write_bytes(new)
            for locale in ("en","th"):
                def eval(g,p,m):
                    return render_generated(path,g,p,raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,m,locale)
                self.assertEqual(eval(2,fixed,VALID)["sample_review_scope"],VALID)
                path.write_bytes(saved);rewritten=sha256(path.read_bytes()).hexdigest()
                hold=eval(2,fixed,VALID)
                self.assertEqual(hold["status"],"hold")
                self.assertEqual(eval(2,rewritten,TRACE),hold)
                self.assertEqual(eval(1,fixed,TRACE),hold)
                self.assertEqual(eval(1,rewritten,TRACE)["sample_review_scope"],TRACE)
                path.write_bytes(new)
