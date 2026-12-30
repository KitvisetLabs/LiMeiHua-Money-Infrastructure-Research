import unittest,tempfile
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_path_scope import local_fixture_path
from wallet_retrieval_read_only import render_read_only
class PathReplacementAdverseTests(unittest.TestCase):
    def test_checked_path_replaced_by_same_bytes_valid_copy(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);path=root/"receipt.sqlite";substitute=root/"substitute.sqlite"
            self.assertTrue(write_receipt(path,raw,*args));self.assertTrue(write_receipt(substitute,raw,*args))
            checked=local_fixture_path(root,"receipt.sqlite");self.assertEqual(checked,path)
            old_stat=checked.stat();new_stat=substitute.stat()
            self.assertNotEqual((old_stat.st_dev,old_stat.st_ino),(new_stat.st_dev,new_stat.st_ino))
            substitute.replace(path)
            self.assertEqual(path.stat().st_ino,new_stat.st_ino)
            marker=render_read_only(checked,*args)
            self.assertEqual(marker["status"],"local-fixture-match")
            self.assertIs(marker["current_state_verified"],False)
    def test_checked_path_missing_after_removal_holds_no_new_file(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);path=root/"receipt.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            checked=local_fixture_path(root,"receipt.sqlite");path.unlink()
            self.assertEqual(render_read_only(checked,*args)["observation"],"unavailable-read")
            self.assertFalse(path.exists())
if __name__=="__main__":unittest.main()
