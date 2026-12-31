import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_trace_coverage import SCOPE
from wallet_gte_trace_receiver_context import PURPOSE,VERSION
from wallet_gte_sample_artifact_validity import VALIDITY_SCOPE
from wallet_gte_neutral_sample_labels import TRACE,VALID
from wallet_gte_review_mode_pin import mode_pin
from wallet_gte_durable_mode_generation import declaration
from wallet_gte_continuity_unavailable import CURRENT
from wallet_gte_current_evidence_class import LABELS,render_evidence
from test_wallet_gte_sample_artifact_validity import scope

class GteCurrentEvidenceClassTests(unittest.TestCase):
    def test_current_trace_and_valid_class_and_repin_adversary(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        malformed=good+b" "
        with TemporaryDirectory() as root:
            path=Path(root)/"fixture"
            for locale in ("en","th"):
                def run(raws,mode,expected_mode=None,continuity=CURRENT):
                    rows,d,r,v=scope(raws)
                    current=declaration(2,mode_pin(mode,r,v))
                    path.write_bytes(current)
                    return render_evidence(path,2,sha256(current).hexdigest(),raws,rows,SCOPE,2,d,PURPOSE,VERSION,r,VALIDITY_SCOPE,v,mode,mode if expected_mode is None else expected_mode,continuity,CURRENT,locale)
                trace=run([good,good],TRACE)
                valid=run([good,good],VALID)
                for result,mode in ((trace,TRACE),(valid,VALID)):
                    self.assertEqual(result["status"],"sequential-local-observations-match")
                    self.assertEqual(result["label"],LABELS[locale][mode])
                    self.assertEqual(result["sample_review_scope"],mode)
                    self.assertFalse(result["continuity_verified"])
                    self.assertFalse(result["simultaneous_state_verified"])
                    self.assertIs(result["marker_validity_verified"],mode==VALID)
                self.assertNotEqual(trace["label"],valid["label"])
                self.assertEqual(run([good,malformed],TRACE),trace)
                hold=run([good,malformed],VALID)
                self.assertEqual(hold["status"],"hold")
                self.assertNotIn("marker_validity_verified",hold)
                self.assertEqual(run([good,good],TRACE,VALID),hold)
                self.assertEqual(run([good,good],VALID,TRACE),hold)
                self.assertEqual(run([good,good],VALID,continuity="uninterrupted-history"),hold)
