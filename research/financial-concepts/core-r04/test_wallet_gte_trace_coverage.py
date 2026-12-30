import unittest
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE,render_coverage
class GteTraceCoverageTests(unittest.TestCase):
    def test_explicit_sample_coverage_and_overclaim(self):
        rows=[[1,"a"*64],[2,"a"*64]]
        fixed=sha256(encode({"coverage":SCOPE,"rows":rows})).hexdigest()
        for locale in ("en","th"):
            ok=render_coverage(rows,SCOPE,2,fixed,locale)
            hold=render_coverage(None,SCOPE,2,fixed,locale)
            self.assertEqual(ok["status"],"sequential-local-observations-match")
            for wrong in ("complete-chronology",None,"all-transitions"):
                self.assertEqual(render_coverage(rows,wrong,2,fixed,locale),hold)
            self.assertEqual(render_coverage(rows,SCOPE,True,fixed,locale),hold)
            self.assertEqual(render_coverage(rows,SCOPE,1,fixed,locale),hold)
            self.assertEqual(render_coverage([[1,"a"*64],[1,"a"*64]],SCOPE,2,fixed,locale),hold)
            self.assertEqual(render_coverage([[1,"a"*64],[2,"b"*64]],SCOPE,2,fixed,locale),hold)
