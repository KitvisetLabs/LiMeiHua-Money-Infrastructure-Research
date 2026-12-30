import hashlib,sqlite3,tempfile,unittest
from pathlib import Path
from contextlib import closing
from wallet_model_observed_metadata_integrity import EXPECTED,inspect
class ObservedMetadataReopenTests(unittest.TestCase):
    def install(self,p):
        raw=Path(__file__).with_name("observed_model_preflight_v1.json").read_bytes()
        with closing(sqlite3.connect(p)) as db:
            db.execute("CREATE TABLE evidence(raw BLOB NOT NULL,digest TEXT NOT NULL)")
            db.execute("INSERT INTO evidence VALUES (?,?)",(raw,hashlib.sha256(raw).hexdigest()));db.commit()
        return raw
    def read(self,p):
        with closing(sqlite3.connect(p)) as db:return db.execute("SELECT raw,digest FROM evidence").fetchone()
    def test_exact_actual_reopen_integrity_not_eligibility(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"metadata.sqlite";self.install(p);raw,d=self.read(p)
            x=inspect(raw,EXPECTED);self.assertEqual(d,EXPECTED);self.assertIs(x["metadata_integrity_verified"],True);self.assertEqual(x["category"],"unavailable")
            self.assertIs(x["actual_model_run_eligible"],False)
    def test_actual_cochange_bytes_and_local_digest_reopen(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"metadata.sqlite";raw=self.install(p)+b" "
            with closing(sqlite3.connect(p)) as db:
                db.execute("UPDATE evidence SET raw=?,digest=?",(raw,hashlib.sha256(raw).hexdigest()));db.commit()
            raw,d=self.read(p);self.assertEqual(hashlib.sha256(raw).hexdigest(),d)
            self.assertEqual(inspect(raw,d)["category"],"hold");self.assertEqual(inspect(raw,EXPECTED)["category"],"hold")
if __name__=="__main__":unittest.main()
