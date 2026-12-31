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
from wallet_gte_current_receipt_context_bytes import render_context_bytes
from test_wallet_gte_sample_artifact_validity import scope
class GteCurrentReceiptContextBytesTests(unittest.TestCase):
    def test_context_bytes_canonical_and_duplicate_repin(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good]; rows,d,r,v=scope(raws)
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            def args(gen,loc):
                dec=declaration(gen,mode_pin(VALID,r,v));path.write_bytes(dec)
                a=(path,gen,sha256(dec).hexdigest(),raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,VALID,VALID,CURRENT,CURRENT,loc)
                pin=sha256(receipt_bytes(render_evidence(*a),gen,a[2],d,loc)).hexdigest()
                return (*a,pin),encode({"generation":gen,"locale":loc,"receipt_digest":pin})
            for loc in ("en","th"):
                a,raw=args(2,loc); pin=sha256(raw).hexdigest()
                initial=render_context_bytes(*a,raw,pin)
                self.assertTrue(initial["synthetic_receipt_match"])
                for bad in (raw+b" ",raw.replace(b'"generation":2',b'"generation":2,"generation":2'),raw.replace(b'"generation":2',b'"generation":true')):
                    self.assertEqual(render_context_bytes(*a,bad,pin)["status"],"hold")
                    self.assertEqual(render_context_bytes(*a,bad,sha256(bad).hexdigest())["status"],"hold")
                old,oldraw=args(1,loc)
                self.assertEqual(render_context_bytes(*old,oldraw,pin)["status"],"hold")
                self.assertTrue(render_context_bytes(*old,oldraw,sha256(oldraw).hexdigest())["synthetic_receipt_match"])
                restored,newraw=args(2,loc)
                self.assertEqual(raw,newraw)
                self.assertEqual(render_context_bytes(*restored,newraw,pin),initial)
                self.assertFalse(initial["continuity_verified"])
