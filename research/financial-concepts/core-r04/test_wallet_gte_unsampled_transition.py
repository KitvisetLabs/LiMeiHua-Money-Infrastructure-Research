import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
from test_wallet_gte_transition_log import trace_digest
class GteUnsampledTransitionTests(unittest.TestCase):
    def test_pinned_sample_trace_does_not_establish_history(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        bad=good+b" "
        expected=trace_digest([(1,sha256(good).hexdigest()),(2,sha256(good).hexdigest())])
        with TemporaryDirectory() as root:
            a=Path(root)/"a"
            a.write_bytes(good);first=sha256(a.read_bytes()).hexdigest()
            a.write_bytes(bad);audit=sha256(a.read_bytes()).hexdigest()
            a.write_bytes(good);last=sha256(a.read_bytes()).hexdigest()
        self.assertNotEqual(audit,first)
        self.assertEqual(trace_digest([(1,first),(2,last)]),expected)
        self.assertNotEqual(trace_digest([(1,first),(2,audit),(3,last)]),expected)
