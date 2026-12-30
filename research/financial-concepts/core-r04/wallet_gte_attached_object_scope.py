"""Synthetic selected-six exact schema and attached object scope."""
from wallet_gte_local_schema_type_gate import NAMES
from wallet_gte_selected_six_schema_definitions import FIXED
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing

def attached_objects(db):
    return tuple(db.execute("SELECT name,type,tbl_name,sql FROM sqlite_master WHERE type IN ('index','trigger') AND tbl_name IN (?,?,?,?,?,?) ORDER BY name",NAMES).fetchall())

def inspect_attached_scope(path,g):
    if context_for(g) is None:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if tuple(db.execute("SELECT name,type,sql FROM sqlite_master WHERE name IN (?,?,?,?,?,?) ORDER BY name",NAMES).fetchall())!=FIXED:return "hold"
            if attached_objects(db)!=():return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
