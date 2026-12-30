"""Fixed declaration schema text scope only; not external provenance."""
from wallet_gte_local_schema_type_gate import selected_types,EXPECTED
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing
DECLARATION_SQL="CREATE TABLE declaration(content TEXT,digest TEXT)"

def inspect_definition(path,g):
    if context_for(g) is None:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if selected_types(db)!=EXPECTED:return "hold"
            if db.execute("SELECT sql FROM sqlite_master WHERE name='declaration' AND type='table'").fetchall()!=[(DECLARATION_SQL,)]:return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
