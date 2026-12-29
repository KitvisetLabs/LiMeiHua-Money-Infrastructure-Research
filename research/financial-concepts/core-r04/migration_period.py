"""Synthetic SQLite schema migration and cadence binding; no real proof or financial use."""
from datetime import date,timedelta
import sqlite3
from fixture_claim_keys import fixture_claim_keys,fixture_period_key

def create_v1(db):
    db.execute("""CREATE TABLE main.fixture_claims(
        campaign TEXT NOT NULL, period TEXT NOT NULL, subject TEXT NOT NULL,
        proof TEXT NOT NULL UNIQUE, PRIMARY KEY(campaign,period,subject))""")
    db.execute("PRAGMA main.user_version=1")
    db.commit()

def schema_valid(db,version):
    """Check intended fixture-column nullability and nonpartial uniqueness, not a security boundary."""
    if version not in (1,2) or db.execute("PRAGMA main.user_version").fetchone()[0]!=version:
        return False
    if db.execute("SELECT 1 FROM sqlite_temp_master WHERE name=? COLLATE NOCASE",("fixture_claims",)).fetchone():return False
    if not db.execute("SELECT 1 FROM main.sqlite_master WHERE type='table' AND name=? COLLATE NOCASE",("fixture_claims",)).fetchone():return False
    expected=["campaign","period","subject","proof"]+(["context_version"] if version==2 else [])
    if db.execute("SELECT 1 FROM main.sqlite_master WHERE type='trigger' AND tbl_name=? COLLATE NOCASE",("fixture_claims",)).fetchone():return False
    if db.execute("SELECT 1 FROM sqlite_temp_master WHERE type='trigger' AND tbl_name=? COLLATE NOCASE",("fixture_claims",)).fetchone():return False
    cols=db.execute("PRAGMA main.table_xinfo(fixture_claims)").fetchall()
    if any(r[6]!=0 for r in cols):return False
    if [r[1] for r in cols]!=expected or any(r[2].upper()!="TEXT" or r[3]!=1 for r in cols):
        return False
    if [r[1] for r in sorted((r for r in cols if r[5]),key=lambda r:r[5])]!=["campaign","period","subject"]:
        return False
    unique=[]
    for idx in db.execute("PRAGMA main.index_list(fixture_claims)").fetchall():
        if idx[2]:
            if idx[4]:return False
            fields=db.execute("SELECT name,coll FROM pragma_index_xinfo(?, 'main') WHERE key=1 ORDER BY seqno",(idx[1],)).fetchall()
            if not all(name is not None and coll=="BINARY" for name,coll in fields):return False
            unique.append(tuple(name for name,coll in fields))
    return sorted(unique)==sorted([("proof",),("campaign","period","subject")])

def migrate_v1_to_v2(db,*,fault=False):
    db.execute("BEGIN IMMEDIATE")
    try:
        if db.execute("PRAGMA main.user_version").fetchone()[0]!=1:
            raise ValueError("unsupported schema version")
        if not schema_valid(db,1):
            raise ValueError("unexpected source schema")
        db.execute("ALTER TABLE main.fixture_claims ADD COLUMN context_version TEXT NOT NULL DEFAULT 'v1'")
        if fault:raise RuntimeError("injected precommit interruption")
        db.execute("PRAGMA main.user_version=2")
        db.commit()
    except BaseException:
        db.rollback()
        raise

def derive_period(cadence,start,end,day):
    if any(type(x) is not date for x in (start,end,day)) or not start<=day<=end:
        raise ValueError("outside-window")
    if cadence=="once":return "once"
    if cadence=="daily":return day.isoformat()
    if cadence=="monthly":return day.isoformat()[:7]
    if cadence in ("weekly","biweekly"):
        n=7 if cadence=="weekly" else 14
        return f"{cadence}:{(start+timedelta(days=((day-start).days//n)*n)).isoformat()}"
    raise ValueError("unsupported cadence")

def reserve_v2(db,*,campaign,cadence,start,end,day,asserted_period,subject,proof,context_version):
    """Only synthetic IDs; asserted period accepted iff derived from explicit calendar policy."""
    if not schema_valid(db,2):
        return "schema-unavailable"
    if context_version!="v2" or not fixture_claim_keys(campaign,subject,proof):
        return "unverified-context"
    try:period=derive_period(cadence,start,end,day)
    except ValueError:return "outside-window-or-policy"
    if not fixture_period_key(asserted_period) or asserted_period!=period:return "wrong-period"
    with db:
        cur=db.execute("INSERT OR IGNORE INTO main.fixture_claims(campaign,period,subject,proof,context_version) VALUES(?,?,?,?,?)",
         (campaign,period,subject,proof,context_version))
    return "reserved-fixture" if cur.rowcount==1 else "duplicate"
