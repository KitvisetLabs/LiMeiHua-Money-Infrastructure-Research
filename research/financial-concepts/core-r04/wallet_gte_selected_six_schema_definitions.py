"""Exact six selected schema text records, not external attestation."""
from wallet_gte_local_schema_type_gate import NAMES
from wallet_gte_single_db_scope_snapshot import capture_row,project_single_row
from wallet_gte_versioned_anchor import context_for
import sqlite3
from pathlib import Path
from contextlib import closing
FIXED=tuple((name,"table",sql) for name,sql in (
    ("anchor_content","CREATE TABLE anchor_content(content TEXT,digest TEXT)"),
    ("declaration","CREATE TABLE declaration(content TEXT,digest TEXT)"),
    ("envelope","CREATE TABLE envelope(content TEXT,digest TEXT)"),
    ("generation","CREATE TABLE generation(value)"),
    ("selection","CREATE TABLE selection(content TEXT)"),
    ("selector_content","CREATE TABLE selector_content(content TEXT,digest TEXT)")))

def inspect_six_definitions(path,g):
    if context_for(g) is None:return "hold"
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            if tuple(db.execute("SELECT name,type,sql FROM sqlite_master WHERE name IN (?,?,?,?,?,?) ORDER BY name",NAMES).fetchall())!=FIXED:return "hold"
            return project_single_row(capture_row(db),g)["status"]
    except (ValueError,TypeError,OSError,sqlite3.Error):return "hold"
