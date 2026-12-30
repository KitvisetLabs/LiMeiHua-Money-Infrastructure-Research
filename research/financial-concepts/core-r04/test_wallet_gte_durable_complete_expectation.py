import unittest,tempfile
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
from wallet_gte_durable_complete_expectation import observe_durable
class GteDurableCompleteExpectationTests(unittest.TestCase):
    def test_expected_file_missing_and_restore(self):
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"complete";later=b"a"*64;earlier=b"b"*64;fixed=sha256(later).hexdigest();p.write_bytes(later)
            with patch("wallet_gte_durable_complete_expectation.observe_complete",return_value=neutral) as read:
                observe_durable(None,None,None,None,None,None,None,None,p,fixed);read.assert_called_once();read.reset_mock()
                p.unlink();self.assertEqual(observe_durable(None,None,None,None,None,None,None,None,p,fixed),neutral)
                p.write_bytes(earlier);self.assertEqual(observe_durable(None,None,None,None,None,None,None,None,p,fixed),neutral)
                for wrong in (later+b' ',b'\xff'*64):
                    p.write_bytes(wrong);self.assertEqual(observe_durable(None,None,None,None,None,None,None,None,p,sha256(wrong).hexdigest()),neutral)
                read.assert_not_called()
                p.write_bytes(later);observe_durable(None,None,None,None,None,None,None,None,p,fixed);read.assert_called_once()
