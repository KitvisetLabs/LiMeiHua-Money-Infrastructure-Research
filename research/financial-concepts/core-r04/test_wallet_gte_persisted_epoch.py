import unittest,tempfile
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
from wallet_gte_declaration_epoch import epoch_bytes
from wallet_gte_persisted_epoch import read_epoch
class GtePersistedEpochTests(unittest.TestCase):
    def test_actual_artifact_missing_restore(self):
        neutral={"observation":"hold","simultaneous_state":None,"authority":False}
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"epoch";later=epoch_bytes(2);fixed=sha256(later).hexdigest()
            old=epoch_bytes(1);p.write_bytes(later)
            with patch("wallet_gte_declaration_epoch.observe_receipt",return_value=neutral) as reader:
                read_epoch(None,None,None,None,None,p,fixed,2);reader.assert_called_once();reader.reset_mock()
                p.unlink();self.assertEqual(read_epoch(None,None,None,None,None,p,fixed,2),neutral)
                p.write_bytes(old);self.assertEqual(read_epoch(None,None,None,None,None,p,fixed,2),neutral)
                self.assertEqual(read_epoch(None,None,None,None,None,p,fixed,1),neutral)
                reader.assert_not_called()
                p.write_bytes(later);read_epoch(None,None,None,None,None,p,fixed,2);reader.assert_called_once()
