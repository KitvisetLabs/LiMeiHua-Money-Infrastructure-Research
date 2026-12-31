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
from wallet_gte_receipt_manifest_observation import observation_pin,observe
from wallet_gte_receipt_observed_set import check_set,record,REQUESTS
from test_wallet_gte_sample_artifact_validity import scope
class GteReceiptObservedSetTests(unittest.TestCase):
    def test_explicit_set_identity_not_history(self):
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
            a,ad=args(2,"en");b,bd=args(1,"th")
            manifest=encode({"fixture-a":ad,"fixture-b":bd}); fixed=sha256(manifest).hexdigest()
            records=[]
            for i,k in enumerate(REQUESTS,1):
                a,_=args(2,"en") if k=="fixture-a" else args(1,"th")
                result=observe(*a,k,k,manifest,fixed,i,observation_pin(fixed,k,i))
                records.append(record(fixed,k,i,result))
            self.assertEqual(records[0]["report_digest"],records[2]["report_digest"])
            raw=encode(records); pin=sha256(raw).hexdigest()
            match=check_set(records,raw,pin,fixed)
            self.assertTrue(match["declared_observed_set_match"])
            self.assertFalse(match["continuity_verified"])
            for bad in ([records[1],records[0],records[2]],[records[0],records[0],records[2]],[dict(records[0],ordinal=True),*records[1:]]):
                self.assertFalse(check_set(bad,raw,pin,fixed)["declared_observed_set_match"])
                rx=encode(bad)
                self.assertFalse(check_set(bad,rx,sha256(rx).hexdigest(),fixed)["declared_observed_set_match"])
            changed=[dict(records[0],report_digest="0"*64),*records[1:]]
            self.assertFalse(check_set(changed,raw,pin,fixed)["declared_observed_set_match"])
            rx=encode(changed)
            self.assertTrue(check_set(changed,rx,sha256(rx).hexdigest(),fixed)["declared_observed_set_match"])
            self.assertEqual(check_set(records,raw,pin,fixed),match)
