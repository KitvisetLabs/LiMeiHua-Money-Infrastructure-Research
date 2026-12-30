"""Synthetic selected SQLite column metadata only."""
from wallet_gte_local_schema_type_gate import selected_types,EXPECTED
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing
PAIR=((0,"content","TEXT",0,None,0,0),(1,"digest","TEXT",0,None,0,0))
FIXED={"anchor_content":PAIR,"declaration":PAIR,"envelope":PAIR,"generation":((0,"value","",0,None,0,0),),"selection":((0,"content","TEXT",0,None,0,0),),"selector_content":PAIR}

def inspect_structure(path,g):
    if context_for(g) is None:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if selected_types(db)!=EXPECTED:return "hold"
            for table,columns in FIXED.items():
                if tuple(db.execute(f"PRAGMA table_xinfo({table})").fetchall())!=columns:return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
