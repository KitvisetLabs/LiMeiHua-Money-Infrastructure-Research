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
from wallet_gte_receipt_observed_set import record,REQUESTS
from wallet_gte_receipt_report_bytes import check_reports
from wallet_gte_receipt_report_schema_policy import policy
from wallet_gte_receipt_policy_report_envelope import envelope
from wallet_gte_receipt_policy_review_set import review_set
from wallet_gte_receipt_policy_review_metadata import snapshot
from wallet_gte_receipt_policy_review_sample_declaration import declaration as sample_declaration
from wallet_gte_receipt_policy_review_sample_pair import sample_pair
from wallet_gte_receipt_policy_review_sample_declaration import check_declaration
from wallet_gte_receipt_policy_review_sample_output import check_outputs,output_set
import os
import json
from test_wallet_gte_sample_artifact_validity import scope
class GteReceiptPolicyReviewSampleOutputTests(unittest.TestCase):
    def test_detached_output_digest_vs_actual_current_pair(self):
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
            records=[]; raw_reports=[]
            for i,k in enumerate(REQUESTS,1):
                a,_=args(2,"en") if k=="fixture-a" else args(1,"th")
                result=observe(*a,k,k,manifest,fixed,i,observation_pin(fixed,k,i))
                records.append(record(fixed,k,i,result))
                raw_reports.append(encode(result))
            raw=encode(records); pin=sha256(raw).hexdigest()
            policy_raw=encode(policy()); policy_pin=sha256(policy_raw).hexdigest()
            ea=envelope("fixture-review-a",policy_pin,pin,fixed); eb=envelope("fixture-review-b",policy_pin,pin,fixed)
            pa=sha256(ea).hexdigest();pb=sha256(eb).hexdigest()
            pins=[pa,pb]; reviews=review_set(pins); rp=sha256(reviews).hexdigest()
            fa=Path(root)/"review-a";fb=Path(root)/"review-b"
            fa.write_bytes(ea);fb.write_bytes(eb)
            initial=[snapshot(fa.stat()),snapshot(fb.stat())]
            d1=sample_declaration(1,initial,rp);d2=sample_declaration(2,initial,rp)
            p1=sha256(d1).hexdigest();p2=sha256(d2).hexdigest()
            ds=[d1,d2];ps=[p1,p2];pair=sample_pair(ps,rp);pp=sha256(pair).hexdigest()
            base=(records,raw,pin,fixed,raw_reports,policy_raw,policy_pin,[fa,fb],pins,reviews,rp)
            o1=check_declaration(*base,initial,1,1,d1,p1);o2=check_declaration(*base,initial,2,2,d2,p2)
            self.assertEqual(o1,o2)
            self.assertTrue(o1["synthetic_sample_declaration_match"])
            digest=sha256(encode(o1)).hexdigest()
            output=output_set(ps,pp,digest); op=sha256(output).hexdigest()
            def run(raw_output,pin_output):
                return check_outputs(*base,[initial,initial],ds,ps,pair,pp,raw_output,pin_output)
            first=run(output,op)
            self.assertTrue(first["synthetic_pair_output_match"])
            self.assertFalse(first["continuity_verified"])
            for bad in (output_set(ps,pp,"0"*64),output_set([p2,p1],pp,digest),output_set(ps,"0"*64,digest)):
                self.assertFalse(run(bad,op)["declared_observed_set_match"])
                self.assertFalse(run(bad,sha256(bad).hexdigest())["declared_observed_set_match"])
            self.assertEqual(run(output,op),first)
