import unittest
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import TRACE,VALID,public_sample
from test_wallet_gte_sample_artifact_validity import scope
class GteNeutralSampleLabelsTests(unittest.TestCase):
    def test_requested_scope_and_neutral_hold(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        for locale in ("en","th"):
            def review(raws,mode,expected,actual=None):
                rows,digest,receiver,fixed=scope(raws)
                return public_sample(raws if actual is None else actual,rows,SCOPE,len(rows),digest,PURPOSE,VERSION,receiver,VALIDITY_SCOPE,fixed,mode,expected,locale)
            t=review([good,good],TRACE,TRACE)
            v=review([good,good],VALID,VALID)
            self.assertNotEqual(t["label"],v["label"])
            self.assertEqual(t["sample_review_scope"],TRACE)
            self.assertEqual(v["sample_review_scope"],VALID)
            hold=review([good,good],VALID,TRACE)
            for bad in (good+b" ",good.replace(b'"authority":false',b'"authority":true')):
                self.assertEqual(review([good,bad],TRACE,TRACE),t)
                self.assertEqual(review([good,bad],VALID,VALID),hold)
            self.assertEqual(review([good,good],"complete-history","complete-history"),hold)
            self.assertEqual(review([good,good],VALID,VALID,actual=[]),hold)
            self.assertNotIn("sample_review_scope",hold)
