"""Explicit synthetic initial endpoint state, never historical attestation."""
from wallet_gte_local_schema_type_gate import NAMES
from wallet_gte_selected_six_schema_definitions import FIXED
from wallet_gte_trigger_endpoint_schema import ENDPOINTS
from wallet_gte_attached_object_scope import attached_objects
from wallet_gte_declared_trigger_identity import EXPECTED
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing
PURPOSE="synthetic-independent-endpoint-phase"
PHASE={"initial": ([(2,"integer")],[]),"later": ([(3,"integer")],[(3,"integer")])}
def inspect_endpoint_phase(path,g,purpose,phase):
    if context_for(g) is None or type(purpose) is not str or purpose!=PURPOSE or type(phase) is not str or phase not in PHASE:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if tuple(db.execute("SELECT name,type,sql FROM sqlite_master WHERE name IN (?,?,?,?,?,?) ORDER BY name",NAMES).fetchall())!=FIXED:return "hold"
            if tuple(db.execute("SELECT name,type,sql FROM sqlite_master WHERE name IN ('audit','unrelated') ORDER BY name").fetchall())!=ENDPOINTS:return "hold"
            if attached_objects(db)!=() or tuple(db.execute("SELECT name,type,tbl_name,sql FROM sqlite_master WHERE type='trigger' ORDER BY name").fetchall())!=EXPECTED:return "hold"
            if db.execute("SELECT name FROM sqlite_master WHERE type='index' AND tbl_name IN ('audit','unrelated')").fetchall():return "hold"
            if (db.execute("SELECT value,typeof(value) FROM unrelated").fetchall(),db.execute("SELECT value,typeof(value) FROM audit").fetchall())!=PHASE[phase]:return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
