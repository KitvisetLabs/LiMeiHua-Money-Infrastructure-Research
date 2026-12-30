"""Synthetic private diagnostic/public local status; no external authority."""
import sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for

def inspect_snapshot(path,g):
    if context_for(g) is None:return "expectation-unavailable"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            row=capture_row(db)
    except (sqlite3.Error,ValueError,TypeError,OSError):return "local-read-unavailable"
    if row is None:return "local-read-unavailable"
    return "single-local-row-match" if project_single_row(row,g)["single_local_row_match"] else "local-content-hold"

def public_snapshot(path,g):
    status=inspect_snapshot(path,g)
    return dict(status="single-local-row-match" if status=="single-local-row-match" else "hold",global_current_verified=False,financial_authority=False,recipient_authenticated=False)
