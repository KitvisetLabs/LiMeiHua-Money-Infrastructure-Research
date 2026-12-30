import unittest
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION,scoped_digest,render_scoped
class GteTraceReceiverContextTests(unittest.TestCase):
    def test_independent_receiver_purpose_version(self):
        rows=[[1,"a"*64],[2,"a"*64]]
        digest=sha256(encode({"coverage":SCOPE,"rows":rows})).hexdigest()
        fixed=scoped_digest(PURPOSE,VERSION,2,digest)
        for locale in ("en","th"):
            ok=render_scoped(rows,SCOPE,2,digest,PURPOSE,VERSION,fixed,locale)
            self.assertEqual(ok["status"],"sequential-local-observations-match")
            hold=render_scoped(None,SCOPE,2,digest,PURPOSE,VERSION,fixed,locale)
            for p,v in (("other",1),(PURPOSE,2),(PURPOSE,True),(None,1)):
                self.assertEqual(render_scoped(rows,SCOPE,2,digest,p,v,fixed,locale),hold)
                self.assertEqual(render_scoped(rows,SCOPE,2,digest,p,v,scoped_digest(p,v,2,digest),locale),hold)
            self.assertEqual(render_scoped(rows,SCOPE,2,digest,PURPOSE,VERSION,"0"*64,locale),hold)
            self.assertEqual(render_scoped(rows,"complete-chronology",2,digest,PURPOSE,VERSION,fixed,locale),hold)
