import json
import os
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier

from journal import Journal

VECTORS=json.loads((Path(__file__).resolve().parent.parent/"ledger-v1"/"vectors.json").read_text(encoding="utf-8"))
FIRST=VECTORS["cases"][0]["entries"][0]
OBS=VECTORS["cases"][0]["observations"]
MEMORY_ONLY=os.environ.get("LMH_MEMORY_ONLY")=="1"

class ResearchTests(unittest.TestCase):
    def test_r01_vectors(self):
        self.assertEqual(VECTORS["schemaVersion"],1)
        self.assertTrue(VECTORS["synthetic"])
        for vector in VECTORS["cases"]:
            with self.subTest(vector=vector["id"]):
                j=Journal()
                try:
                    actual={"outcomes":[j.post(e) for e in vector["entries"]],"reconciliation":j.reconcile(vector["observations"])}
                    self.assertEqual(actual,vector["expected"])
                    posted=actual["outcomes"].count("posted")
                    self.assertEqual(j.counts()[0],posted)
                    self.assertEqual(j.counts()[2],posted)
                finally:
                    j.close()
    def test_rollback_injected_failure(self):
        j=Journal()
        try:
            with self.assertRaisesRegex(RuntimeError,"synthetic failure"):
                j.post(FIRST,fail_after_first_posting=True)
            self.assertEqual(j.counts(),(0,0,0))
            self.assertEqual(j.post(FIRST),"posted")
            self.assertEqual(j.counts(),(1,2,1))
            self.assertEqual(j.post(FIRST),"duplicate-noop")
        finally:
            j.close()
    def test_serialized_image_reopen(self):
        j=Journal()
        self.assertEqual(j.post(FIRST),"posted")
        image=j.db.serialize()
        expected=j.reconcile(OBS)
        j.close()
        k=Journal()
        try:
            k.db.deserialize(image)
            self.assertEqual(k.post(FIRST),"duplicate-noop")
            self.assertEqual(k.reconcile(OBS),expected)
            self.assertEqual(k.counts(),(1,2,1))
        finally:
            k.close()
    @unittest.skipIf(MEMORY_ONLY,"read-only local sandbox; CI runs durable file tests")
    def test_file_close_reopen(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"synthetic.db")
            j=Journal(path)
            self.assertEqual(j.post(FIRST),"posted")
            expected=j.reconcile(OBS)
            j.close()
            k=Journal(path)
            try:
                self.assertEqual(k.post(FIRST),"duplicate-noop")
                self.assertEqual(k.reconcile(OBS),expected)
                self.assertEqual(k.counts(),(1,2,1))
            finally:
                k.close()
    def _race(self,second,expected):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"synthetic.db")
            init=Journal(path);init.close()
            start=Barrier(2)
            def worker(event):
                j=Journal(path)
                try:
                    start.wait(timeout=5)
                    return j.post(event)
                finally:
                    j.close()
            with ThreadPoolExecutor(max_workers=2) as pool:
                a=pool.submit(worker,FIRST);b=pool.submit(worker,second)
                self.assertCountEqual([a.result(timeout=15),b.result(timeout=15)],expected)
            check=Journal(path)
            try:
                self.assertEqual(check.counts(),(1,2,1))
                self.assertEqual(check.reconcile(OBS),VECTORS["cases"][0]["expected"]["reconciliation"])
            finally:
                check.close()
    @unittest.skipIf(MEMORY_ONLY,"read-only local sandbox; CI runs durable file tests")
    def test_concurrent_duplicate_event(self):
        self._race(FIRST,["posted","duplicate-noop"])
    @unittest.skipIf(MEMORY_ONLY,"read-only local sandbox; CI runs durable file tests")
    def test_concurrent_operation_conflict(self):
        second=dict(FIRST,eventId="distinct-event",evidenceRef="distinct-evidence")
        self._race(second,["posted","operation-conflict"])
    @unittest.skipIf(MEMORY_ONLY,"read-only local sandbox; CI runs durable file tests")
    def test_busy_writer_fails_closed(self):
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/"synthetic.db")
            a=Journal(path);b=Journal(path,timeout=0.01)
            try:
                a.db.execute("BEGIN IMMEDIATE")
                with self.assertRaises(sqlite3.OperationalError):
                    b.post(FIRST)
                a.db.execute("ROLLBACK")
                self.assertEqual(b.counts(),(0,0,0))
                self.assertEqual(b.post(FIRST),"posted")
            finally:
                if a.db.in_transaction: a.db.execute("ROLLBACK")
                a.close();b.close()

if __name__=="__main__":
    unittest.main(verbosity=2)
