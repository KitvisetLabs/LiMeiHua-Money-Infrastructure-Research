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
from wallet_gte_receipt_request_manifest import render_manifest
from test_wallet_gte_sample_artifact_validity import scope
class GteReceiptRequestManifestTests(unittest.TestCase):
    def test_fixed_request_manifest_scope_and_repin(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[good,good]; rows,d,r,v=scope(raws)
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            def args(gen,loc):
                dec=declaration(gen,mode_pin(VALID,r,v));path.write_bytes(dec)
                a=(path,gen,sha256(dec).hexdigest(),raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,VALID,VALID,CURRENT,CURRENT,loc)
                pin=sha256(receipt_bytes(render_evidence(*a),gen,a[2],d,loc)).hexdigest()
                raw=encode({"generation":gen,"locale":loc,"receipt_digest":pin})
                return (*a,pin,raw),sha256(raw).hexdigest()
            a,ad=args(2,"en"); b,bd=args(1,"th")
            manifest=encode({"fixture-a":ad,"fixture-b":bd}); fixed=sha256(manifest).hexdigest()
            self.assertTrue(render_manifest(*b,"fixture-b","fixture-b",manifest,fixed)["synthetic_receipt_match"])
            a,_=args(2,"en")
            good_result=render_manifest(*a,"fixture-a","fixture-a",manifest,fixed)
            self.assertTrue(good_result["synthetic_receipt_match"])
            self.assertFalse(good_result["continuity_verified"])
            self.assertEqual(render_manifest(*a,"fixture-b","fixture-a",manifest,fixed)["status"],"hold")
            self.assertEqual(render_manifest(*a,"fixture-b","fixture-b",manifest,fixed)["status"],"hold")
            swapped=encode({"fixture-a":bd,"fixture-b":ad})
            self.assertEqual(render_manifest(*a,"fixture-b","fixture-b",swapped,fixed)["status"],"hold")
            self.assertTrue(render_manifest(*a,"fixture-b","fixture-b",swapped,sha256(swapped).hexdigest())["synthetic_receipt_match"])
            alias=encode({"fixture-a":ad,"fixture-b":ad})
            self.assertEqual(render_manifest(*a,"fixture-a","fixture-a",alias,sha256(alias).hexdigest())["status"],"hold")
