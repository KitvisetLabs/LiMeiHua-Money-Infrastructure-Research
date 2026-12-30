"""Synthetic read-only actual local receipt; not global side-effect proof."""
import sqlite3
from pathlib import Path
from contextlib import closing
from wallet_retrieval_single_capture import validate_capture
from wallet_retrieval_neutral_observation import render
def capture_read_only(path):
    try:
        uri=Path(path).resolve().as_uri()+"?mode=ro"
        with closing(sqlite3.connect(uri,uri=True)) as db:
            rows=db.execute("SELECT request,result FROM receipt").fetchall()
            return rows[0] if len(rows)==1 else None
    except (sqlite3.Error,ValueError,TypeError,OSError):return None
def render_read_only(path,case,scope,locale,terms):
    row=capture_read_only(path)
    return render(validate_capture(row,case,scope,locale,terms),"local-read-at-observation" if row is not None else "unavailable-read")
