import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION,scoped_digest,render_scoped
def digest(rows):
    return sha256(encode({"coverage":SCOPE,"rows":rows})).hexdigest()
class GteActualReceiverContextTests(unittest.TestCase):
    def test_fixed_context_holds_changed_sample_but_cochange_passes(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        a=sha256(good).hexdigest()
        pin=digest([[1,a],[2,a]])
        fixed=scoped_digest(PURPOSE,VERSION,2,pin)
        with TemporaryDirectory() as root:
            p=Path(root)/"fixture";p.write_bytes(good)
            first=sha256(p.read_bytes()).hexdigest()
            p.write_bytes(good+b" ");second=sha256(p.read_bytes()).hexdigest()
        rows=[[1,first],[2,second]]
        changed=digest(rows)
        for locale in ("en","th"):
            hold=render_scoped(None,SCOPE,2,pin,PURPOSE,VERSION,fixed,locale)
            self.assertEqual(render_scoped(rows,SCOPE,2,changed,PURPOSE,VERSION,fixed,locale),hold)
            self.assertEqual(render_scoped(rows,SCOPE,2,pin,PURPOSE,VERSION,fixed,locale),hold)
            self.assertEqual(render_scoped(rows,SCOPE,2,changed,PURPOSE,VERSION,scoped_digest(PURPOSE,VERSION,2,changed),locale)["status"],"sequential-local-observations-match")
