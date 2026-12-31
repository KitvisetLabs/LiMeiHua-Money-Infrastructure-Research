import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import VALID
from wallet_gte_review_mode_pin import mode_pin
from wallet_gte_durable_mode_generation import declaration
from wallet_gte_continuity_unavailable import CURRENT
from wallet_gte_current_evidence_class import render_evidence
from wallet_gte_current_receipt import receipt_bytes
from wallet_gte_current_receipt_lifecycle import render_context
from test_wallet_gte_sample_artifact_validity import scope
class GteCurrentReceiptLifecycleTests(unittest.TestCase):
    def test_context_locale_generation_and_restoration(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good]; rows,d,r,v=scope(raws)
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            def args(gen,loc):
                dec=declaration(gen,mode_pin(VALID,r,v));path.write_bytes(dec)
                a=(path,gen,sha256(dec).hexdigest(),raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,VALID,VALID,CURRENT,CURRENT,loc)
                pin=sha256(receipt_bytes(render_evidence(*a),gen,a[2],d,loc)).hexdigest()
                return (*a,pin),{"generation":gen,"locale":loc,"receipt_digest":pin}
            for loc,other in (("en","th"),("th","en")):
                a,pin=args(2,loc); initial=render_context(*a,pin)
                self.assertTrue(initial["synthetic_receipt_match"])
                old,oldpin=args(1,loc)
                self.assertEqual(render_context(*old,pin)["status"],"hold")
                self.assertTrue(render_context(*old,oldpin)["synthetic_receipt_match"])
                swap,swappin=args(2,other)
                self.assertEqual(render_context(*swap,pin)["status"],"hold")
                self.assertTrue(render_context(*swap,swappin)["synthetic_receipt_match"])
                restored,restoredpin=args(2,loc)
                self.assertEqual(pin,restoredpin)
                self.assertEqual(render_context(*restored,pin),initial)
                self.assertFalse(initial["continuity_verified"])
                self.assertEqual(render_context(*restored,dict(pin,generation=True))["status"],"hold")
