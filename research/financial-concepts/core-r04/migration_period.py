"""Synthetic SQLite schema migration and cadence binding; no real proof or financial use."""
from datetime import date,timedelta
import sqlite3

def create_v1(db):
    db.execute("""CREATE TABLE fixture_claims(
        campaign TEXT NOT NULL, period TEXT NOT NULL, subject TEXT NOT NULL,
        proof TEXT NOT NULL UNIQUE, PRIMARY KEY(campaign,period,subject))""")
    db.execute("PRAGMA user_version=1")
    db.commit()

def migrate_v1_to_v2(db,*,fault=False):
    if db.execute("PRAGMA user_version").fetchone()[0]!=1:
        raise ValueError("unsupported schema version")
    if {r[1] for r in db.execute("PRAGMA table_info(fixture_claims)")}!={"campaign","period","subject","proof"}:
        raise ValueError("unexpected source schema")
    db.execute("BEGIN IMMEDIATE")
    try:
        db.execute("ALTER TABLE fixture_claims ADD COLUMN context_version TEXT NOT NULL DEFAULT 'v1'")
        if fault:raise RuntimeError("injected precommit interruption")
        db.execute("PRAGMA user_version=2")
        db.commit()
    except BaseException:
        db.rollback()
        raise

def derive_period(cadence,start,end,day):
    if any(type(x) is not date for x in (start,end,day)) or not start<=day<=end:
        raise ValueError("outside-window")
    if cadence=="once":return "once"
    if cadence=="daily":return day.isoformat()
    if cadence=="monthly":return day.strftime("%Y-%m")
    if cadence in ("weekly","biweekly"):
        n=7 if cadence=="weekly" else 14
        return f"{cadence}:{(start+timedelta(days=((day-start).days//n)*n)).isoformat()}"
    raise ValueError("unsupported cadence")

def reserve_v2(db,*,campaign,cadence,start,end,day,asserted_period,subject,proof,context_version):
    """Only synthetic IDs; asserted period accepted iff derived from explicit calendar policy."""
    if db.execute("PRAGMA user_version").fetchone()[0]!=2:
        return "schema-unavailable"
    if context_version!="v2" or not all(isinstance(x,str) and x.startswith(prefix) for x,prefix in (
      (campaign,"campaign-fixture-"),(subject,"subject-fixture-"),(proof,"proof-fixture-"))):
        return "unverified-context"
    try:period=derive_period(cadence,start,end,day)
    except ValueError:return "outside-window-or-policy"
    if asserted_period!=period:return "wrong-period"
    with db:
        cur=db.execute("INSERT OR IGNORE INTO fixture_claims(campaign,period,subject,proof,context_version) VALUES(?,?,?,?,?)",
         (campaign,period,subject,proof,context_version))
    return "reserved-fixture" if cur.rowcount==1 else "duplicate"
