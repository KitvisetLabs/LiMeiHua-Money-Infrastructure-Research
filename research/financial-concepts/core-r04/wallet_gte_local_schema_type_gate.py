"""Selected local synthetic table names and types only."""
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing
NAMES=("anchor_content","declaration","envelope","generation","selection","selector_content")
EXPECTED=tuple((s,"table") for s in NAMES)

def selected_types(db):
    return tuple(db.execute("SELECT name,type FROM sqlite_master WHERE name IN (?,?,?,?,?,?) ORDER BY name",NAMES).fetchall())

def inspect_schema_type(path,g):
    if context_for(g) is None:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if selected_types(db)!=EXPECTED:return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
