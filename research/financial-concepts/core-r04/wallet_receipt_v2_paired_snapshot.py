"""Same-database synthetic paired snapshot, not external independence or authority."""
import sqlite3
from contextlib import closing
from pathlib import Path
from wallet_receipt_v2_origin import origin_benchmark
PIN=b'["lmh-v2-local-pair",2,"fixture-review-v2",4,19]'
SCHEMA="CREATE TABLE fixture_pair (role TEXT, generation INTEGER, tick INTEGER)"
ROWS=[("candidate",4,19),("reference",4,19)]
def paired_snapshot(path,*,pair_bytes=None):
    out=origin_benchmark(None,None)
    out["local_paired_snapshot_matched"]=False
    if pair_bytes is None:return out
    if type(pair_bytes) is not bytes or pair_bytes!=PIN:
        out["category"]="hold";return out
    try:
        p=Path(path)
        if not p.is_file() or p.stat().st_size>65536:return out
        with closing(sqlite3.connect(p.resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("PRAGMA trusted_schema=OFF")
            if db.execute("SELECT sql FROM sqlite_schema WHERE type='table' AND name='fixture_pair'").fetchall()!=[(SCHEMA,)]:return out
            rows=db.execute("SELECT role,generation,tick FROM fixture_pair ORDER BY role LIMIT 3").fetchall()
    except (OSError,TypeError,ValueError,sqlite3.Error):return out
    out["category"]="local-paired-fixture-match" if rows==ROWS else "hold"
    out["local_paired_snapshot_matched"]=rows==ROWS
    return out
