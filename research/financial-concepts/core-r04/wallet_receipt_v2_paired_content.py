"""Local generated pair: independently scoped version/content in one read."""
import sqlite3
from contextlib import closing
from pathlib import Path
from wallet_receipt_v2_paired_snapshot import paired_snapshot
PIN=b'["lmh-v2-local-pair-content",2,"fixture-review-v2",4,19,"fixture-content-v2"]'
SCHEMA="CREATE TABLE fixture_pair_content (role TEXT, version INTEGER, scope TEXT, generation INTEGER, tick INTEGER, digest TEXT)"
ROWS=[(r,2,"fixture-review-v2",4,19,"fixture-content-v2") for r in ("candidate","reference")]
def paired_content(path,*,content_bytes=None):
    out=paired_snapshot(None);out["local_paired_content_matched"]=False
    if content_bytes is None:return out
    if type(content_bytes) is not bytes or content_bytes!=PIN:
        out["category"]="hold";return out
    try:
        p=Path(path)
        if not p.is_file() or p.stat().st_size>65536:return out
        with closing(sqlite3.connect(p.resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("PRAGMA trusted_schema=OFF")
            if db.execute("SELECT sql FROM sqlite_schema WHERE type='table' AND name='fixture_pair_content'").fetchall()!=[(SCHEMA,)]:return out
            rows=db.execute("SELECT role,version,scope,generation,tick,digest FROM fixture_pair_content ORDER BY role LIMIT 3").fetchall()
    except (OSError,TypeError,ValueError,sqlite3.Error):return out
    good=rows==ROWS
    out["category"]="local-paired-content-match" if good else "hold"
    out["local_paired_snapshot_matched"]=good;out["local_paired_content_matched"]=good
    return out
