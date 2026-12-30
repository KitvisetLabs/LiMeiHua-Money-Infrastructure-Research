import unittest
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION,scoped_digest,render_scoped
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE,validity_pin,render_validated
def scope(raws):
    rows=[[i,sha256(raw).hexdigest()] for i,raw in enumerate(raws,1)]
    digest=sha256(encode({"coverage":SCOPE,"rows":rows})).hexdigest()
    receiver=scoped_digest(PURPOSE,VERSION,len(rows),digest)
    return rows,digest,receiver,validity_pin(receiver,VALIDITY_SCOPE)
class GteSampleArtifactValidityTests(unittest.TestCase):
    def test_trace_matches_but_invalid_artifact_held(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        for locale in ("en","th"):
            rows,digest,receiver,fixed=scope([good,good])
            def evaluate(raws,rs=rows,d=digest,r=receiver,e=fixed,v=VALIDITY_SCOPE):
                return render_validated(raws,rs,SCOPE,2,d,PURPOSE,VERSION,r,v,e,locale)
            self.assertEqual(evaluate([good,good])["status"],"sequential-local-observations-match")
            hold=evaluate(None)
            self.assertEqual(evaluate([good,good+b" "]),hold)
            self.assertEqual(evaluate([good,good],v="digest-only"),hold)
            for bad in (good+b" ",good.replace(b'"authority":false',b'"authority":true')):
                rs,d,r,e=scope([good,bad])
                self.assertEqual(render_scoped(rs,SCOPE,2,d,PURPOSE,VERSION,r,locale)["status"],"sequential-local-observations-match")
                self.assertEqual(evaluate([good,bad],rs,d,r,e),hold)
