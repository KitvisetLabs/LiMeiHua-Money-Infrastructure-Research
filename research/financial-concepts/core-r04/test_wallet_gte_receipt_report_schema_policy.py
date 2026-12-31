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
from wallet_gte_receipt_report_schema_policy import check_policy,policy
import json
from test_wallet_gte_sample_artifact_validity import scope
class GteReceiptReportSchemaPolicyTests(unittest.TestCase):
    def test_independent_policy_pin_and_unsupported_versions(self):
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
            baseline=policy(); policy_raw=encode(baseline); policy_pin=sha256(policy_raw).hexdigest()
            match=check_policy(records,raw,pin,fixed,raw_reports,policy_raw,policy_pin)
            self.assertTrue(match["synthetic_schema_policy_match"])
            self.assertFalse(match["continuity_verified"])
            for altered in (dict(baseline,version=2),dict(baseline,version=True),dict(baseline,false_flags=[]),dict(baseline,keys=baseline["keys"]+["unexpected"]),dict(baseline,locale_order=list(reversed(baseline["locale_order"][:2]))+["en"]),dict(baseline,scope="live-history")):
                bad=encode(altered)
                self.assertFalse(check_policy(records,raw,pin,fixed,raw_reports,bad,policy_pin)["declared_observed_set_match"])
                self.assertFalse(check_policy(records,raw,pin,fixed,raw_reports,bad,sha256(bad).hexdigest())["declared_observed_set_match"])
            self.assertFalse(check_policy(records,raw,pin,fixed,raw_reports,policy_raw,None)["declared_observed_set_match"])
            self.assertEqual(check_policy(records,raw,pin,fixed,raw_reports,policy_raw,policy_pin),match)
