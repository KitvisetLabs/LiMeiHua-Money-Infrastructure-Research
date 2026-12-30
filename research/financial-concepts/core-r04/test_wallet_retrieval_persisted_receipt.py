import unittest,sqlite3,tempfile,json
from pathlib import Path
from wallet_retrieval_persisted_receipt import write_receipt,reopen_receipt
class PersistedRetrievalTests(unittest.TestCase):
    def test_actual_temp_db_reopen_and_wrong_context(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"r.sqlite"
            self.assertTrue(write_receipt(path,raw,"q1","past-local","en",["wallet","receipt","verified"]))
            self.assertEqual(reopen_receipt(path,"q1","past-local","en",["wallet","receipt","verified"])["source_id"],"fixture-past-en")
            self.assertEqual(reopen_receipt(path,"q2","past-local","th",["wallet","receipt"])["category"],"hold")
    def test_mutated_source_pointer_and_duplicates_hold(self):
        raw=Path(__file__).with_name("retrieval_fixture_v1.json").read_bytes()
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"r.sqlite";args=("q4","unknown","en",["wallet"])
            self.assertTrue(write_receipt(path,raw,*args))
            self.assertEqual(reopen_receipt(path,*args)["category"],"unavailable")
            with sqlite3.connect(path) as db:
                original=db.execute("SELECT request FROM receipt").fetchone()[0]
                altered=json.loads(original);altered["source_digest"]="other"
                db.execute("UPDATE receipt SET request=?",(json.dumps(altered,sort_keys=True,separators=(",",":")),))
            db.close()
            self.assertEqual(reopen_receipt(path,*args)["category"],"hold")
            with sqlite3.connect(path) as db:
                db.execute("UPDATE receipt SET request=?",(original,))
                db.execute("INSERT INTO receipt SELECT * FROM receipt")
            db.close()
            self.assertEqual(reopen_receipt(path,*args)["category"],"hold")
if __name__=="__main__":unittest.main()
