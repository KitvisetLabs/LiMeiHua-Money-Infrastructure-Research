import unittest,tempfile
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_file_observation import observe_file,render_observation
class RetrievalFileObservationTests(unittest.TestCase):
    def test_expected_prior_identity_replacement_held(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);p=root/"receipt.sqlite";sub=root/"substitute.sqlite"
            self.assertTrue(write_receipt(p,raw,*args));expected=observe_file(root,"receipt.sqlite")
            self.assertEqual(render_observation(root,"receipt.sqlite",expected,*args)["status"],"local-fixture-match")
            self.assertTrue(write_receipt(sub,raw,*args));sub.replace(p)
            self.assertNotEqual(observe_file(root,"receipt.sqlite"),expected)
            self.assertEqual(render_observation(root,"receipt.sqlite",expected,*args)["status"],"hold")
            new=observe_file(root,"receipt.sqlite")
            marker=render_observation(root,"receipt.sqlite",new,*args)
            self.assertEqual(marker["status"],"local-fixture-match");self.assertIs(marker["current_state_verified"],False)
    def test_missing_expected_or_path_holds(self):
        args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            self.assertEqual(render_observation(root,"receipt.sqlite",None,*args)["status"],"hold")
            self.assertFalse((root/"receipt.sqlite").exists())
if __name__=="__main__":unittest.main()
