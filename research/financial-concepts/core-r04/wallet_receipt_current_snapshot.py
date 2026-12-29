"""Synthetic independent current oracle SQLite snapshot and re-opened evidence."""
from contextlib import closing
import sqlite3
from wallet_receipt_current_evidence import current_panel,_EXPECTED_CURRENT
from wallet_receipt_versioned_panel import render_versioned_status
_SCHEMA="CREATE TABLE fixture_current (state TEXT, scope TEXT, generation INTEGER, tick INTEGER, revocation TEXT, digest TEXT)"
def fixture_snapshot(evidence):
    # Only original synthetic fixtures; not a general persistence API.
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute(_SCHEMA)
        db.execute("INSERT INTO fixture_current VALUES (?,?,?,?,?,?)",evidence)
        db.commit()
        return db.serialize()
def snapshot_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,independent_snapshot,submitted_current,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(independent_snapshot) is not bytes or len(independent_snapshot)>65536:return hold()
    try:
        with closing(sqlite3.connect(":memory:")) as db:
            db.deserialize(independent_snapshot)
            db.execute("PRAGMA trusted_schema=OFF")
            if db.execute("SELECT sql FROM sqlite_schema WHERE type='table' AND name='fixture_current'").fetchall()!=[(_SCHEMA,)]:return hold()
            rows=db.execute("SELECT state,scope,generation,tick,revocation,digest FROM fixture_current LIMIT 2").fetchall()
    except (sqlite3.Error,ValueError):return hold()
    if len(rows)!=1:return hold()
    if type(submitted_current) is not tuple or len(submitted_current)!=len(rows[0]) or any(type(a) is not type(b) or a!=b for a,b in zip(submitted_current,rows[0])):return hold()
    return current_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,current_evidence=rows[0],locale=locale)
