import unittest,sqlite3,tempfile
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt
from wallet_retrieval_single_capture import capture
from wallet_retrieval_neutral_observation import render_past,render_observed
class NeutralObservationTests(unittest.TestCase):
    def test_render_past_vs_actual_later_mutation(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q1","past-local","en",["wallet","receipt","verified"])
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            old=capture(path);got=render_observed(path,*args)
            self.assertEqual(got["observation"],"local-read-at-observation")
            self.assertEqual(got["status"],"local-fixture-match")
            with sqlite3.connect(path) as db:db.execute("UPDATE receipt SET result=result||' '")
            db.close()
            self.assertEqual(render_past(old,*args)["observation"],"historical-capture")
            self.assertEqual(render_past(old,*args)["status"],"local-fixture-match")
            fresh=render_observed(path,*args);self.assertEqual(fresh["status"],"hold")
            for x in (got,fresh,render_past(old,*args)):
                self.assertNotIn("source_id",x);self.assertNotIn("terms",x)
                self.assertIs(x["current_state_verified"],False);self.assertIs(x["financial_authority"],False);self.assertIs(x["model_executed"],False)
    def test_declared_unavailable_distinguished_from_missing_read(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes();args=("q4","unknown","en",["wallet"])
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"receipt.sqlite";self.assertTrue(write_receipt(path,raw,*args))
            self.assertEqual(render_observed(path,*args)["status"],"declared-unavailable")
            self.assertEqual(render_observed(Path(d)/"missing.sqlite",*args)["observation"],"unavailable-read")
if __name__=="__main__":unittest.main()
