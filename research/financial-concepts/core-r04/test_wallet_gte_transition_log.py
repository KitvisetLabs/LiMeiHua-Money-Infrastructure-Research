import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
from wallet_gte_public_serialization import encode
def trace_digest(rows):
    return sha256(encode(rows)).hexdigest()
class GteTransitionLogTests(unittest.TestCase):
    def test_independent_full_trace_holds_omission_and_replay(self):
        good=encode({"observation":"sequential-local-match","simultaneous_state":None,"authority":False})
        bad=good+b" "
        plan=[(1,sha256(good).hexdigest()),(2,sha256(bad).hexdigest()),(3,sha256(good).hexdigest())]
        expected=trace_digest(plan)
        rows=[]
        with TemporaryDirectory() as root:
            p=Path(root)/"fixture"
            for i,raw in enumerate((good,bad,good),1):
                p.write_bytes(raw);rows.append((i,sha256(p.read_bytes()).hexdigest()))
        self.assertEqual(trace_digest(rows),expected)
        for altered in (rows[::2],rows+[rows[0]],list(reversed(rows)),[rows[0],rows[0],rows[2]],[(1,rows[0][1]),(2,rows[0][1]),(3,rows[2][1])]):
            self.assertNotEqual(trace_digest(altered),expected)
            self.assertEqual(altered[-1][1],rows[-1][1])
