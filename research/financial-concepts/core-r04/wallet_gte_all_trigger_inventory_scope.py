"""Synthetic zero-main-trigger scope, conservative and selected content only."""
from wallet_gte_local_schema_type_gate import NAMES
from wallet_gte_selected_six_schema_definitions import FIXED
from wallet_gte_attached_object_scope import attached_objects
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing
PURPOSE="synthetic-zero-main-trigger"
def inspect_trigger_scope(path,g,purpose):
    if context_for(g) is None or type(purpose) is not str or purpose!=PURPOSE:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if tuple(db.execute("SELECT name,type,sql FROM sqlite_master WHERE name IN (?,?,?,?,?,?) ORDER BY name",NAMES).fetchall())!=FIXED:return "hold"
            if attached_objects(db)!=() or db.execute("SELECT name FROM sqlite_master WHERE type='trigger'").fetchall():return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
