"""R03 recovery probes for synthetic database files only."""
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from journal import Journal, normalize, fingerprint

VECTORS=json.loads((Path(__file__).resolve().parent.parent/"ledger-v1"/"vectors.json").read_text(encoding="utf-8"))
FIRST=VECTORS["cases"][0]["entries"][0]
MEMORY_ONLY=os.environ.get("LMH_MEMORY_ONLY")=="1"

def accept_synthetic_notification(db,row):
    """Only durable receiver-side idempotency marker; not an external effect."""
    db.execute("CREATE TABLE IF NOT EXISTS inbox(scope TEXT NOT NULL,event_id TEXT NOT NULL,PRIMARY KEY(scope,event_id))")
    db.execute("BEGIN IMMEDIATE")
    try:
        result=db.execute("INSERT OR IGNORE INTO inbox VALUES (?,?)",row).rowcount
        db.execute("COMMIT")
        return result==1
    except BaseException:
        if db.in_transaction:db.execute("ROLLBACK")
        raise

class RecoveryTests(unittest.TestCase):
    def test_synthetic_outbox_redelivery(self):
        sender=Journal();receiver=sqlite3.connect(":memory:",isolation_level=None)
        try:
            self.assertEqual(sender.post(FIRST),"posted")
            row=sender.db.execute("SELECT scope,event_id FROM outbox").fetchone()
            self.assertTrue(accept_synthetic_notification(receiver,row))
            image=receiver.serialize();receiver.close()
            receiver=sqlite3.connect(":memory:",isolation_level=None);receiver.deserialize(image)
            self.assertFalse(accept_synthetic_notification(receiver,row))
            self.assertEqual(receiver.execute("SELECT count(*) FROM inbox").fetchone()[0],1)
            self.assertEqual(sender.counts(),(1,2,1))
        finally:
            sender.close();receiver.close()
    def _child(self,path,mode):
        program="""
import json, os, sys
from journal import Journal,normalize,fingerprint
path,mode,payload=sys.argv[1:]
entry=json.loads(payload); j=Journal(path)
if mode=='partial':
    error,net=normalize(entry)
    assert error is None
    scope,event=entry['scope'],entry['eventId']
    j.db.execute('BEGIN IMMEDIATE')
    j.db.execute('INSERT INTO events VALUES(?,?,?,?,?,?,?)',(scope,event,entry['operationId'],entry['kind'],entry['evidenceRef'],None,fingerprint(entry,net)))
    (account,asset),value=next(iter(net.items()))
    j.db.execute('INSERT INTO postings VALUES(?,?,?,?,?)',(scope,event,account,asset,str(value)))
    os._exit(17)
if mode=='committed':
    assert j.post(entry)=='posted'
    os._exit(18)
raise ValueError(mode)
"""
        return subprocess.run([sys.executable,"-B","-c",program,path,mode,json.dumps(FIRST)],cwd=str(Path(__file__).resolve().parent),capture_output=True,text=True,timeout=20)
    @unittest.skipIf(MEMORY_ONLY,"read-only local sandbox; CI runs disk process interruption")
    def test_process_exit_inside_transaction(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"synthetic.db")
            j=Journal(path);j.close()
            result=self._child(path,"partial")
            self.assertEqual(result.returncode,17,result.stderr)
            j=Journal(path)
            try:
                self.assertEqual(j.counts(),(0,0,0))
                self.assertEqual(j.post(FIRST),"posted")
                self.assertEqual(j.counts(),(1,2,1))
            finally:j.close()
    @unittest.skipIf(MEMORY_ONLY,"read-only local sandbox; CI runs disk process interruption")
    def test_process_exit_after_commit_before_ack(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"synthetic.db")
            j=Journal(path);j.close()
            result=self._child(path,"committed")
            self.assertEqual(result.returncode,18,result.stderr)
            j=Journal(path)
            try:
                self.assertEqual(j.counts(),(1,2,1))
                self.assertEqual(j.post(FIRST),"duplicate-noop")
                self.assertEqual(j.counts(),(1,2,1))
            finally:j.close()

if __name__=="__main__":
    unittest.main(verbosity=2)
