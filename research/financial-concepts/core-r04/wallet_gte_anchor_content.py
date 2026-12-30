"""Offline anchor content gate: separate local fixture declaration, no trusted issuer."""
import hashlib,json,sqlite3
from pathlib import Path
from contextlib import closing
EXPECTED_RAW='{"generation":2,"scope":"synthetic-local-pair","version":1,"witness":"fixture-local-anchor"}'
def digest_text(raw):return hashlib.sha256(raw.encode("utf-8")).hexdigest()
EXPECTED_DIGEST=digest_text(EXPECTED_RAW)
def write_content_anchor(path):
    with closing(sqlite3.connect(path)) as db:
        with db:db.execute("CREATE TABLE anchor_content(content TEXT,digest TEXT)");db.execute("INSERT INTO anchor_content VALUES(?,?)",(EXPECTED_RAW,EXPECTED_DIGEST))
def read_content_anchor(path):
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            rows=db.execute("SELECT content,digest FROM anchor_content").fetchall()
        if len(rows)!=1:return None
        raw,stored=rows[0]
        if type(raw) is not str or type(stored) is not str or raw!=EXPECTED_RAW or stored!=EXPECTED_DIGEST or digest_text(raw)!=EXPECTED_DIGEST:return None
        return json.loads(raw)["generation"]
    except (sqlite3.Error,ValueError,TypeError,OSError,UnicodeError):return None
