import unittest,tempfile
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_path_scope import render_scoped,local_fixture_path
class RetrievalPathScopeTests(unittest.TestCase):
    def test_exact_name_missing_and_invalid_path(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q1","past-local","en",["wallet","receipt","verified"],"en")
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);p=root/"receipt.sqlite"
            self.assertEqual(render_scoped(root,"receipt.sqlite",*args)["status_label"],"Evidence on hold");self.assertFalse(p.exists())
            self.assertTrue(write_receipt(p,raw,*args[:-1]))
            self.assertEqual(render_scoped(root,"receipt.sqlite",*args)["status_label"],"Synthetic record matched")
            for name in ("../receipt.sqlite",str(p),"receipt.sqlite?mode=rw",None,123):
                self.assertIsNone(local_fixture_path(root,name))
    def test_symlink_not_accepted_even_if_valid_target(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q1","past-local","en",["wallet","receipt","verified"],"en")
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/"scope";root.mkdir();target=Path(d)/"other.sqlite"
            self.assertTrue(write_receipt(target,raw,*args[:-1]))
            (root/"receipt.sqlite").symlink_to(target)
            self.assertIsNone(local_fixture_path(root,"receipt.sqlite"))
            self.assertEqual(render_scoped(root,"receipt.sqlite",*args)["status_label"],"Evidence on hold")
if __name__=="__main__":unittest.main()
