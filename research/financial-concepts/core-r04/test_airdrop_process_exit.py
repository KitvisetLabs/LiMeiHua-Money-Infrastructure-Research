import unittest,sqlite3,subprocess,sys,tempfile
from pathlib import Path
from airdrop_reservation_store import ReservationStore
from gateway_journal import GatewayJournal
from marker_reconciliation_view import inspect
CHILD="""
import sqlite3,os,sys
db=sqlite3.connect(sys.argv[1])
db.execute('BEGIN IMMEDIATE')
db.execute("INSERT INTO fixture_reservations VALUES('fixture-c','fixture-r','fixture-p')")
if sys.argv[2]=='before':os._exit(73)
db.execute("INSERT INTO fixture_pending_delivery VALUES('fixture-p','synthetic-pending')")
db.commit()
os._exit(74)
"""
class ProcessProbeTests(unittest.TestCase):
    def test_inmemory_partial_rollback(self):
        db=sqlite3.connect(":memory:")
        try:
            s=ReservationStore(db,{},{});db.execute("BEGIN")
            db.execute("INSERT INTO fixture_reservations VALUES('fixture-c','fixture-r','fixture-p')")
            db.rollback()
            self.assertEqual(inspect(s.state,"reserved")["state"],"empty-review")
        finally:db.close()
    def test_inmemory_pair_not_delivery(self):
        db=sqlite3.connect(":memory:")
        try:
            s=ReservationStore(db,{},{})
            db.execute("INSERT INTO fixture_reservations VALUES('fixture-c','fixture-r','fixture-p')")
            db.execute("INSERT INTO fixture_pending_delivery VALUES('fixture-p','synthetic-pending')")
            db.commit();r=inspect(s.state,"reserved")
            self.assertEqual(r["state"],"fixture-pairs-observed");self.assertFalse(r["actual_delivery_verified"])
        finally:db.close()
    def file_probe(self,stage,rc,expected):
        with tempfile.TemporaryDirectory() as d:
            p=str(Path(d)/"fixture.sqlite");db=sqlite3.connect(p)
            try:
                self.assertEqual(db.execute("PRAGMA journal_mode=WAL").fetchone()[0],"wal")
                ReservationStore(db,{}, {})
            finally:db.close()
            r=subprocess.run([sys.executable,"-c",CHILD,p,stage],capture_output=True,timeout=15)
            self.assertEqual(r.returncode,rc,r.stderr)
            reopen=sqlite3.connect(p)
            try:
                s=ReservationStore(reopen,{},{});self.assertEqual(inspect(s.state,"reserved")["state"],expected)
                self.assertFalse(inspect(s.state,"reserved")["retry_authorized"])
            finally:reopen.close()
    def test_file_process_exit_before_commit(self):self.file_probe("before",73,"empty-review")
    def test_file_process_exit_after_commit(self):self.file_probe("after",74,"fixture-pairs-observed")
