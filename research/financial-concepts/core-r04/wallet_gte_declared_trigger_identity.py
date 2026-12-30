"""Explicit one-trigger local fixture scope; no external authority."""
from wallet_gte_local_schema_type_gate import NAMES
from wallet_gte_selected_six_schema_definitions import FIXED
from wallet_gte_attached_object_scope import attached_objects
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing
PURPOSE="synthetic-one-audit-trigger"
SQL="CREATE TRIGGER unrelated_audit AFTER UPDATE ON unrelated BEGIN INSERT INTO audit VALUES(new.value); END"
EXPECTED=(("unrelated_audit","trigger","unrelated",SQL),)
def inspect_declared_trigger(path,g,purpose):
    if context_for(g) is None or type(purpose) is not str or purpose!=PURPOSE:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if tuple(db.execute("SELECT name,type,sql FROM sqlite_master WHERE name IN (?,?,?,?,?,?) ORDER BY name",NAMES).fetchall())!=FIXED:return "hold"
            if attached_objects(db)!=():return "hold"
            if tuple(db.execute("SELECT name,type,tbl_name,sql FROM sqlite_master WHERE type='trigger' ORDER BY name").fetchall())!=EXPECTED:return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
