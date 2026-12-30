import unittest,tempfile,sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_local_pair_capture import write_pair
from wallet_gte_versioned_anchor import write_versioned_anchor
from wallet_gte_selector_content import write_selector_content
from wallet_gte_durable_declaration import write_declaration
from wallet_gte_declared_trigger_identity import SQL
from wallet_gte_independent_endpoint_phase import inspect_endpoint_phase,PURPOSE
from hashlib import sha256
from wallet_gte_endpoint_phase_receipt import receipt,inspect_receipt
from wallet_gte_receipt_expected_artifact import inspect_expected_artifact
class GteReceiptExpectedArtifactTests(unittest.TestCase):
    def test_fixed_receipt_against_actual_restore(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"single.sqlite";write_pair(p)
            for w in (write_versioned_anchor,write_selector_content,write_declaration):self.assertTrue(w(p,2))
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("CREATE TABLE generation(value)");db.execute("INSERT INTO generation VALUES(2)");db.execute("CREATE TABLE unrelated(value)");db.execute("INSERT INTO unrelated VALUES(2)");db.execute("CREATE TABLE audit(value)");db.execute(SQL)
            raw=receipt("later");expected=sha256(raw).hexdigest();a=Path(d)/'expected.txt';a.write_bytes(expected.encode());pin=sha256(a.read_bytes()).hexdigest()
            self.assertEqual(inspect_receipt(p,raw,expected,"later"),"hold")
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE unrelated SET value=3")
            self.assertEqual(inspect_receipt(p,raw,expected,"later"),"single-local-row-match")
            self.assertEqual(inspect_expected_artifact(p,a,pin,raw,'later'),'single-local-row-match')
            a.unlink();self.assertEqual(inspect_expected_artifact(p,a,pin,raw,'later'),'hold')
            for wrong in (expected.encode()+b'\n',b'\xff'*64):
                a.write_bytes(wrong);self.assertEqual(inspect_expected_artifact(p,a,sha256(wrong).hexdigest(),raw,'later'),'hold')
            a.write_bytes(expected.encode());self.assertEqual(inspect_expected_artifact(p,a,pin,raw,'later'),'single-local-row-match')
            with closing(sqlite3.connect(p)) as db:
                with db:db.execute("UPDATE unrelated SET value=2");db.execute("DELETE FROM audit")
            self.assertEqual(inspect_receipt(p,raw,expected,"later"),"hold")
            old=receipt("initial");self.assertEqual(inspect_receipt(p,old,expected,"initial"),"hold")
            a.write_bytes(sha256(old).hexdigest().encode());self.assertEqual(inspect_expected_artifact(p,a,pin,old,'initial'),'hold')
            self.assertEqual(inspect_expected_artifact(p,a,sha256(a.read_bytes()).hexdigest(),old,'initial'),'single-local-row-match')
            self.assertEqual(inspect_endpoint_phase(p,2,PURPOSE,None),"hold")
