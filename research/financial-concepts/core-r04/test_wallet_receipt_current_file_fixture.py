from contextlib import closing
import sqlite3,tempfile,unittest
from pathlib import Path
from wallet_receipt_current_evidence import _EXPECTED_CURRENT
from wallet_receipt_current_file_fixture import write_original_fixture,read_original_fixture
class FileBoundaryTests(unittest.TestCase):
    def setUp(self):
        try:self.tmp=tempfile.TemporaryDirectory()
        except (OSError,PermissionError):self.skipTest("local temporary filesystem not writable")
        self.addCleanup(self.tmp.cleanup)
        self.p=Path(self.tmp.name)/"current.sqlite"
        write_original_fixture(self.p,_EXPECTED_CURRENT)
    def test_reopen(self):self.assertEqual(read_original_fixture(self.p),_EXPECTED_CURRENT)
    def test_readonly_not_global_immutable(self):
        with closing(sqlite3.connect(self.p.resolve().as_uri()+"?mode=ro",uri=True)) as readonly:
            with self.assertRaises(sqlite3.OperationalError):readonly.execute("UPDATE fixture_current SET generation=2")
        with closing(sqlite3.connect(self.p)) as writer:
            writer.execute("UPDATE fixture_current SET generation=2");writer.commit()
        actual=read_original_fixture(self.p)
        self.assertNotEqual(actual,_EXPECTED_CURRENT);self.assertEqual(actual[2],2)
    def test_existing_file_not_overwritten(self):
        with self.assertRaises(ValueError):write_original_fixture(self.p,_EXPECTED_CURRENT)
        self.assertEqual(read_original_fixture(self.p),_EXPECTED_CURRENT)
if __name__=="__main__":unittest.main()
