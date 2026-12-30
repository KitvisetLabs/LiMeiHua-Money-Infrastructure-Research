"""Fourth local declaration record, separate domain, still not trusted provenance."""
import sqlite3
from contextlib import closing
from pathlib import Path
from wallet_gte_anchor_content import digest_text
from wallet_gte_versioned_anchor import context_for
from wallet_gte_content_selector_gate import project_content_selector
from wallet_gte_localized_availability import FLAGS
RAW={2:'{"generation":2,"purpose":"fixture-independent-declaration","scope":"synthetic-local-pair","version":1}',3:'{"generation":3,"purpose":"fixture-independent-declaration","scope":"synthetic-local-pair","version":1}'}
def write_declaration(path,g):
    if type(g) is not int or g not in RAW:return False
    raw=RAW[g]
    with closing(sqlite3.connect(path)) as db:
        with db:db.execute("CREATE TABLE declaration(content TEXT,digest TEXT)");db.execute("INSERT INTO declaration VALUES(?,?)",(raw,digest_text(raw)))
    return True
def read_declaration(path):
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:rows=db.execute("SELECT content,digest FROM declaration").fetchall()
        for g,raw in RAW.items():
            if rows==[(raw,digest_text(raw))]:return g
    except (sqlite3.Error,ValueError,TypeError,OSError):pass
    return None
def project_durable_declaration(pair,anchor,selector,declaration,context):
    out=dict(status="hold",**dict.fromkeys(FLAGS,False))
    if type(context) is not dict or "generation" not in context:return out
    expected=context_for(context["generation"])
    if expected is None or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    g=read_declaration(declaration)
    if g is None:out["status"]="local-evidence-unavailable";return out
    return project_content_selector(pair,anchor,selector,context,g)
