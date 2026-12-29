"""Local generated fixture file reopen experiment. Never use on user databases."""
from contextlib import closing
import sqlite3
from pathlib import Path
from wallet_receipt_current_snapshot import _SCHEMA
def write_original_fixture(path,evidence):
    # exclusive creation, only for fresh test-file paths
    p=Path(path)
    try:
        with p.open("xb"):pass
    except FileExistsError:raise ValueError("fixture must not exist")
    with closing(sqlite3.connect(p)) as db:
        db.execute(_SCHEMA)
        db.execute("INSERT INTO fixture_current VALUES (?,?,?,?,?,?)",evidence)
        db.commit()
def read_original_fixture(path):
    p=Path(path)
    if not p.is_file() or p.stat().st_size>65536:return None
    try:
        with closing(sqlite3.connect(p.resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("PRAGMA trusted_schema=OFF")
            if db.execute("SELECT sql FROM sqlite_schema WHERE type='table' AND name='fixture_current'").fetchall()!=[(_SCHEMA,)]:return None
            rows=db.execute("SELECT state,scope,generation,tick,revocation,digest FROM fixture_current LIMIT 2").fetchall()
    except sqlite3.Error:return None
    return rows[0] if len(rows)==1 else None
