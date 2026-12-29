import unittest,sqlite3,subprocess,sys,tempfile
from pathlib import Path
from gateway_journal import GatewayJournal
from marker_reconciliation_view import inspect
CHILD="""
import sqlite3,os,sys
db=sqlite3.connect(sys.argv[1])
db.execute('BEGIN IMMEDIATE')
db.execute("INSERT INTO fixture_gateway VALUES('fixture-i','fixture-e')")
if sys.argv[2]=='before':os._exit(73)
db.execute("INSERT INTO fixture_outbox VALUES('fixture-e','synthetic-pending')")
db.commit()
os._exit(74)
"""
class MerchantProcessTests(unittest.TestCase):
    def test_memory_rollback(self):
        db=sqlite3.connect(":memory:")
        try:
            g=GatewayJournal(db,{},{});db.execute("BEGIN")
            db.execute("INSERT INTO fixture_gateway VALUES('fixture-i','fixture-e')");db.rollback()
            self.assertEqual(inspect(g.summary,"accepted")["state"],"empty-review")
        finally:db.close()
    def test_memory_pair_not_delivery(self):
        db=sqlite3.connect(":memory:")
        try:
            g=GatewayJournal(db,{},{});db.execute("INSERT INTO fixture_gateway VALUES('fixture-i','fixture-e')")
            db.execute("INSERT INTO fixture_outbox VALUES('fixture-e','synthetic-pending')");db.commit()
            r=inspect(g.summary,"accepted");self.assertEqual(r["state"],"fixture-pairs-observed");self.assertFalse(r["actual_payment_verified"]);self.assertFalse(r["retry_authorized"])
        finally:db.close()
    def probe(self,stage,code,state):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"fixture.sqlite");db=sqlite3.connect(p)
            try:
                self.assertEqual(db.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal");GatewayJournal(db,{}, {})
            finally:db.close()
            r=subprocess.run([sys.executable,"-c",CHILD,p,stage],capture_output=True,timeout=15)
            self.assertEqual(r.returncode,code,r.stderr)
            reopen=sqlite3.connect(p)
            try:
                g=GatewayJournal(reopen,{},{});v=inspect(g.summary,"accepted");self.assertEqual(v["state"],state);self.assertFalse(v["retry_authorized"])
            finally:reopen.close()
    def test_file_before_commit(self):self.probe("before",73,"empty-review")
    def test_file_after_commit(self):self.probe("after",74,"fixture-pairs-observed")
