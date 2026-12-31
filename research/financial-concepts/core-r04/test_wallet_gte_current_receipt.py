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
from wallet_gte_continuity_unavailable import CURRENT
from wallet_gte_current_evidence_class import render_evidence
from wallet_gte_current_receipt import receipt_bytes,render_receipt
from test_wallet_gte_sample_artifact_validity import scope

class GteCurrentReceiptTests(unittest.TestCase):
    def test_same_public_trace_label_different_receipt(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            for locale in ("en","th"):
                def args(raws,mode=TRACE):
                    rows,d,r,v=scope(raws)
                    dec=declaration(2,mode_pin(mode,r,v))
                    path.write_bytes(dec)
                    return (path,2,sha256(dec).hexdigest(),raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,mode,mode,CURRENT,CURRENT,locale)
                a=args([good,good]); current=render_evidence(*a)
                pin=sha256(receipt_bytes(current,a[1],a[2],a[7],locale)).hexdigest()
                accepted=render_receipt(*a,pin)
                self.assertTrue(accepted["synthetic_receipt_match"])
                self.assertFalse(accepted["continuity_verified"])
                b=args([good,good+b" "]); other=render_evidence(*b)
                self.assertEqual(current,other)
                hold=render_receipt(*b,pin)
                self.assertEqual(hold["status"],"hold")
                self.assertNotIn("synthetic_receipt_match",hold)
                co=sha256(receipt_bytes(other,b[1],b[2],b[7],locale)).hexdigest()
                self.assertNotEqual(pin,co)
                self.assertTrue(render_receipt(*b,co)["synthetic_receipt_match"])
                v=args([good,good],VALID)
                self.assertEqual(render_receipt(*v,pin),hold)
                self.assertEqual(render_receipt(*v,None),hold)
