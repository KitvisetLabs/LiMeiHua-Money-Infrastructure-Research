import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import TRACE,VALID,public_sample
from wallet_gte_localized_availability import FLAGS
from test_wallet_gte_sample_artifact_validity import scope
class GteActualSampleLabelNoDowngradeTests(unittest.TestCase):
    def test_invalid_middle_cannot_downgrade_valid_review(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        raws=[]
        with TemporaryDirectory() as root:
            p=Path(root)/"fixture"
            for raw in (good,good+b" ",good):
                p.write_bytes(raw);raws.append(p.read_bytes())
        for locale in ("en","th"):
            def review(items,mode,expected):
                rows,digest,receiver,fixed=scope(items)
                return public_sample(items,rows,SCOPE,len(rows),digest,PURPOSE,VERSION,receiver,VALIDITY_SCOPE,fixed,mode,expected,locale)
            hold=review(raws,VALID,VALID)
            self.assertEqual(hold["status"],"hold")
            self.assertEqual(review(raws,TRACE,VALID),hold)
            trace=review(raws,TRACE,TRACE)
            valid=review(raws[::2],VALID,VALID)
            self.assertEqual(trace["sample_review_scope"],TRACE)
            self.assertEqual(valid["sample_review_scope"],VALID)
            self.assertNotEqual(trace["label"],valid["label"])
            for result in (hold,trace,valid):
                self.assertFalse(result["simultaneous_state_verified"])
                self.assertTrue(all(result[k] is False for k in FLAGS))
                self.assertNotIn("raws",result)
                self.assertNotIn("digest",result)
