import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE,render_coverage
class GteActualSampleCoverageTests(unittest.TestCase):
    def test_actual_middle_omission_is_not_full_chronology(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        expected_rows=[[1,sha256(good).hexdigest()],[2,sha256(good).hexdigest()]]
        fixed=sha256(encode({"coverage":SCOPE,"rows":expected_rows})).hexdigest()
        with TemporaryDirectory() as root:
            p=Path(root)/"fixture"
            p.write_bytes(good);first=sha256(p.read_bytes()).hexdigest()
            p.write_bytes(good+b" ");middle=sha256(p.read_bytes()).hexdigest()
            p.write_bytes(good);last=sha256(p.read_bytes()).hexdigest()
        self.assertNotEqual(middle,first)
        rows=[[1,first],[2,last]]
        actual=[[1,first],[2,middle],[3,last]]
        for locale in ("en","th"):
            hold=render_coverage(None,SCOPE,2,fixed,locale)
            self.assertEqual(render_coverage(rows,SCOPE,2,fixed,locale)["status"],"sequential-local-observations-match")
            self.assertEqual(render_coverage(actual,SCOPE,3,fixed,locale),hold)
            over="complete-chronology"
            changed=sha256(encode({"coverage":over,"rows":rows})).hexdigest()
            self.assertEqual(render_coverage(rows,over,2,changed,locale),hold)
