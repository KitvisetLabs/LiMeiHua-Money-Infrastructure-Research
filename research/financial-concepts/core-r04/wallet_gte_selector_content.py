"""Versioned exact local selector metadata; not signed or rollback-resistant."""
import sqlite3
from pathlib import Path
from contextlib import closing
from wallet_gte_anchor_content import digest_text
RAW={2:'{"generation":2,"purpose":"synthetic-selector-review","scope":"synthetic-local-pair","version":1}',3:'{"generation":3,"purpose":"synthetic-selector-review","scope":"synthetic-local-pair","version":1}'}
def write_selector_content(path,g):
    if type(g) is not int or g not in RAW:return False
    raw=RAW[g]
    with closing(sqlite3.connect(path)) as db:
        with db:db.execute("CREATE TABLE selector_content(content TEXT,digest TEXT)");db.execute("INSERT INTO selector_content VALUES(?,?)",(raw,digest_text(raw)))
    return True
def read_selector_content(path):
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:rows=db.execute("SELECT content,digest FROM selector_content").fetchall()
        if len(rows)!=1:return None
        for g,raw in RAW.items():
            if rows==[(raw,digest_text(raw))]:return g
    except (sqlite3.Error,ValueError,TypeError,OSError):pass
    return None
