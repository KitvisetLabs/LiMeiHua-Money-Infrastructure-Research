"""Research-only synthetic SQLite journal; no providers, secrets or real funds."""
import json
import re
import sqlite3
from collections import defaultdict

SCHEMA = """
CREATE TABLE IF NOT EXISTS events (
 scope TEXT NOT NULL, event_id TEXT NOT NULL, operation_id TEXT NOT NULL,
 kind TEXT NOT NULL CHECK(kind IN ('settlement','reversal')),
 evidence_ref TEXT NOT NULL, reverses_event_id TEXT, fingerprint TEXT NOT NULL,
 PRIMARY KEY(scope,event_id), UNIQUE(scope,evidence_ref),
 FOREIGN KEY(scope,reverses_event_id) REFERENCES events(scope,event_id),
 CHECK((kind='settlement' AND reverses_event_id IS NULL) OR
       (kind='reversal' AND reverses_event_id IS NOT NULL))
);
CREATE UNIQUE INDEX IF NOT EXISTS one_settlement_per_operation
 ON events(scope,operation_id) WHERE kind='settlement';
CREATE UNIQUE INDEX IF NOT EXISTS one_full_reversal_per_event
 ON events(scope,reverses_event_id) WHERE kind='reversal';
CREATE TABLE IF NOT EXISTS postings (
 scope TEXT NOT NULL, event_id TEXT NOT NULL, account_id TEXT NOT NULL,
 asset_id TEXT NOT NULL, units TEXT NOT NULL,
 PRIMARY KEY(scope,event_id,account_id,asset_id),
 FOREIGN KEY(scope,event_id) REFERENCES events(scope,event_id)
);
CREATE TABLE IF NOT EXISTS outbox (
 scope TEXT NOT NULL, event_id TEXT NOT NULL, pending INTEGER NOT NULL CHECK(pending=1),
 PRIMARY KEY(scope,event_id),
 FOREIGN KEY(scope,event_id) REFERENCES events(scope,event_id)
);
"""

def ident(value):
    return isinstance(value,str) and bool(value) and value.strip()==value

def units(value):
    return isinstance(value,str) and re.fullmatch(r"(0|-?[1-9][0-9]*)",value) is not None

def normalize(e):
    """Validate fixture shape and per-asset balance. Units remain text in SQLite."""
    if not isinstance(e,dict) or not all(ident(e.get(k)) for k in ("scope","eventId","operationId","evidenceRef")):
        return "invalid-shape",None
    kind=e.get("kind")
    if kind not in ("settlement","reversal") or (kind=="settlement" and "reversesEventId" in e) or (kind=="reversal" and not ident(e.get("reversesEventId"))):
        return "invalid-shape",None
    ps=e.get("postings")
    if not isinstance(ps,list) or len(ps)<2 or any(not isinstance(p,dict) or not ident(p.get("accountId")) or not ident(p.get("assetId")) or not units(p.get("units")) or p["units"]=="0" for p in ps):
        return "invalid-shape",None
    net={ (p["accountId"],p["assetId"]):int(p["units"]) for p in ps}
    if len(net)!=len(ps):
        return "duplicate-posting",None
    by_asset=defaultdict(int)
    for (_,asset),v in net.items():
        by_asset[asset]+=v
    if any(by_asset.values()):
        return "unbalanced-asset",None
    return None,net

def fingerprint(e,net):
    return json.dumps([e["scope"],e["eventId"],e["operationId"],e["kind"],e["evidenceRef"],e.get("reversesEventId"),sorted((a,b,str(v)) for (a,b),v in net.items())],ensure_ascii=False,separators=(",",":"))

class Journal:
    """Only the synthetic scoped operation/evidence/journal/outbox transaction."""
    def __init__(self,path=":memory:",timeout=5.0):
        self.db=sqlite3.connect(path,timeout=timeout,isolation_level=None)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript(SCHEMA)
    def close(self):
        self.db.close()
    def post(self,e,fail_after_first_posting=False):
        error,net=normalize(e)
        if error:
            return error
        self.db.execute("BEGIN IMMEDIATE")
        try:
            result=self._post(e,net,fail_after_first_posting)
            self.db.execute("COMMIT")
            return result
        except BaseException:
            if self.db.in_transaction:
                self.db.execute("ROLLBACK")
            raise
    def _post(self,e,net,fail):
        scope,event,op=e["scope"],e["eventId"],e["operationId"]
        f=fingerprint(e,net)
        db=self.db
        prior=db.execute("SELECT fingerprint FROM events WHERE scope=? AND event_id=?",(scope,event)).fetchone()
        if prior:
            return "duplicate-noop" if prior[0]==f else "event-conflict"
        if db.execute("SELECT 1 FROM events WHERE scope=? AND evidence_ref=?",(scope,e["evidenceRef"])).fetchone():
            return "evidence-conflict"
        if e["kind"]=="settlement":
            if db.execute("SELECT 1 FROM events WHERE scope=? AND operation_id=? AND kind='settlement'",(scope,op)).fetchone():
                return "operation-conflict"
        else:
            target=e["reversesEventId"]
            original=db.execute("SELECT kind,operation_id FROM events WHERE scope=? AND event_id=?",(scope,target)).fetchone()
            if original!=("settlement",op):
                return "reversal-target-missing"
            if db.execute("SELECT 1 FROM events WHERE scope=? AND reverses_event_id=?",(scope,target)).fetchone():
                return "already-reversed"
            original_net={(a,b):int(v) for a,b,v in db.execute("SELECT account_id,asset_id,units FROM postings WHERE scope=? AND event_id=?",(scope,target))}
            if net!={k:-v for k,v in original_net.items()}:
                return "reversal-mismatch"
        db.execute("INSERT INTO events VALUES (?,?,?,?,?,?,?)",(scope,event,op,e["kind"],e["evidenceRef"],e.get("reversesEventId"),f))
        for i,((account,asset),value) in enumerate(sorted(net.items())):
            db.execute("INSERT INTO postings VALUES (?,?,?,?,?)",(scope,event,account,asset,str(value)))
            if fail and i==0:
                raise RuntimeError("synthetic failure after first posting")
        db.execute("INSERT INTO outbox VALUES (?,?,1)",(scope,event))
        return "posted"
    def reconcile(self,observations):
        result=[]
        for o in observations:
            if not isinstance(o,dict) or not all(ident(o.get(k)) for k in ("scope","accountId","assetId","observationRef")) or not units(o.get("observedDeltaUnits")):
                result.append({"status":"invalid-observation"});continue
            journal=sum(int(row[0]) for row in self.db.execute("SELECT units FROM postings WHERE scope=? AND account_id=? AND asset_id=?",(o["scope"],o["accountId"],o["assetId"])))
            diff=int(o["observedDeltaUnits"])-journal
            result.append({"status":"match" if diff==0 else "variance","journalDeltaUnits":str(journal),"differenceUnits":str(diff)})
        return result
    def counts(self):
        return tuple(self.db.execute("SELECT count(*) FROM "+table).fetchone()[0] for table in ("events","postings","outbox"))
