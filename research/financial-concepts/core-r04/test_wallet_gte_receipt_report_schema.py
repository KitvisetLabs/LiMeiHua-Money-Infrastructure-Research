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
from wallet_gte_receipt_report_schema import check_schema,KEYS
import json
from test_wallet_gte_sample_artifact_validity import scope
class GteReceiptReportSchemaTests(unittest.TestCase):
    def test_schema_authority_and_unknown_field_repin(self):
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
            match=check_schema(records,raw,pin,fixed,raw_reports)
            self.assertTrue(match["synthetic_report_schema_match"])
            self.assertFalse(match["continuity_verified"])
            first=json.loads(raw_reports[0])
            self.assertEqual(set(first),KEYS)
            for altered in (dict(first,financial_authority=True),dict(first,financial_authority=0),dict(first,unexpected="fixture"),dict(first,locale="th"),dict(first,observation_method="other"),{k:v for k,v in first.items() if k!="recipient_authenticated"}):
                bad=encode(altered)
                changed=[dict(records[0],report_digest=sha256(bad).hexdigest()),*records[1:]]
                changed_raw=encode(changed); changed_pin=sha256(changed_raw).hexdigest()
                report_list=[bad,*raw_reports[1:]]
                self.assertTrue(check_reports(changed,changed_raw,changed_pin,fixed,report_list)["declared_observed_set_match"])
                self.assertFalse(check_schema(changed,changed_raw,changed_pin,fixed,report_list)["declared_observed_set_match"])
            self.assertEqual(check_schema(records,raw,pin,fixed,raw_reports),match)
