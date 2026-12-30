import sqlite3,tempfile,unittest
from pathlib import Path
from contextlib import closing
import test_wallet_model_origin_admission as fixture
from wallet_model_origin_admission import ORIGIN
from wallet_model_admission_record import record,valid_record
class AdmissionRecordTests(unittest.TestCase):
    def actual(self):
        ins=fixture.OriginAdmissionTests().inputs();return record(*ins,ORIGIN,ORIGIN),ins[-1]
    def test_actual_database_reopen(self):
        rec,d=self.actual()
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"admission.sqlite"
            with closing(sqlite3.connect(path)) as db:
                db.execute("CREATE TABLE records (evidence BLOB NOT NULL)");db.execute("INSERT INTO records VALUES (?)",(rec,));db.commit()
            with closing(sqlite3.connect(path)) as db:
                self.assertTrue(valid_record(db.execute("SELECT evidence FROM records").fetchone()[0],d))
    def test_actual_database_mutation_reopen(self):
        rec,d=self.actual()
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"admission.sqlite"
            with closing(sqlite3.connect(path)) as db:
                db.execute("CREATE TABLE records (evidence BLOB NOT NULL)");db.execute("INSERT INTO records VALUES (?)",(rec,));db.commit()
            with closing(sqlite3.connect(path)) as db:
                db.execute("UPDATE records SET evidence=?",(rec.replace(b'"model_executed":false',b'"model_executed":true'),));db.commit()
            with closing(sqlite3.connect(path)) as db:
                self.assertFalse(valid_record(db.execute("SELECT evidence FROM records").fetchone()[0],d))
    def test_missing_expected_digest_or_origin(self):
        rec,d=self.actual();self.assertFalse(valid_record(rec,None));self.assertFalse(valid_record(rec,"0"*64))
        self.assertIsNone(record(*fixture.OriginAdmissionTests().inputs(),None,ORIGIN))
if __name__=="__main__":unittest.main()
