"""Inert local synthetic comparison: matching peers cannot authorize action."""
from contextlib import closing
import sqlite3
from wallet_receipt_current_snapshot import snapshot_panel,_SCHEMA
def read_fixture_snapshot(snapshot):
    if type(snapshot) is not bytes or len(snapshot)>65536:return None
    try:
        with closing(sqlite3.connect(":memory:")) as db:
            db.deserialize(snapshot)
            db.execute("PRAGMA trusted_schema=OFF")
            if db.execute("SELECT sql FROM sqlite_schema WHERE type='table' AND name='fixture_current'").fetchall()!=[(_SCHEMA,)]:return None
            rows=db.execute("SELECT state,scope,generation,tick,revocation,digest FROM fixture_current LIMIT 2").fetchall()
    except (sqlite3.Error,ValueError):return None
    return rows[0] if len(rows)==1 else None
def peer_comparison(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,left_snapshot,right_snapshot,independent_snapshot,locale=None):
    left,right=map(read_fixture_snapshot,(left_snapshot,right_snapshot))
    agreement=left is not None and right is not None and left==right
    panel=snapshot_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,independent_snapshot=independent_snapshot,submitted_current=left if agreement else None,locale=locale)
    return {"naive_peer_agreement_marker":agreement,"strict_local_review_marker":panel["category"]=="review","actual_action":False,"real_transfer":False,"identity_verified":False}
