import unittest,tempfile,hashlib
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_single_capture import capture
from wallet_retrieval_read_only import render_read_only
class ReadOnlyCaptureTests(unittest.TestCase):
    def test_actual_missing_file_not_created_retained_adverse(self):
        args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            old=Path(d)/"ordinary.sqlite";new=Path(d)/"readonly.sqlite"
            self.assertIsNone(capture(old));self.assertTrue(old.exists())
            self.assertEqual(render_read_only(new,*args)["observation"],"unavailable-read")
            self.assertFalse(new.exists())
    def test_existing_file_hash_unchanged_local_sample(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt #.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            before=hashlib.sha256(path.read_bytes()).hexdigest()
            files=set(Path(d).iterdir())
            got=render_read_only(path,*args)
            self.assertEqual(got["status"],"local-fixture-match");self.assertIs(got["current_state_verified"],False)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(),before)
            self.assertEqual(set(Path(d).iterdir()),files)
if __name__=="__main__":unittest.main()
