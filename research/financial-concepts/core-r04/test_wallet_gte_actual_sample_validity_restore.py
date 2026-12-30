import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION,render_scoped
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE,render_validated
from test_wallet_gte_sample_artifact_validity import scope
class GteActualSampleValidityRestoreTests(unittest.TestCase):
    def test_actual_full_trace_invalid_but_valid_endpoints_match(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        planned=scope([good,good])
        raws=[]
        with TemporaryDirectory() as root:
            p=Path(root)/"fixture"
            for raw in (good,good+b" ",good):
                p.write_bytes(raw);raws.append(p.read_bytes())
        full=scope(raws)
        for locale in ("en","th"):
            def validate(items,pins):
                rows,digest,receiver,fixed=pins
                return render_validated(items,rows,SCOPE,len(rows),digest,PURPOSE,VERSION,receiver,VALIDITY_SCOPE,fixed,locale)
            hold=validate(None,planned)
            self.assertEqual(validate(raws,full),hold)
            rows,digest,receiver,_=full
            self.assertEqual(render_scoped(rows,SCOPE,3,digest,PURPOSE,VERSION,receiver,locale)["status"],"sequential-local-observations-match")
            self.assertEqual(validate(raws[::2],planned)["status"],"sequential-local-observations-match")
            self.assertEqual(validate(raws,planned),hold)
