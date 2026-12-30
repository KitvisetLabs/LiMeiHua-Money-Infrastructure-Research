"""Two separately declared synthetic release fixtures, not external freshness."""
import sqlite3
from contextlib import closing
from pathlib import Path
from wallet_gte_anchor_content import EXPECTED_RAW,digest_text
from wallet_gte_receiver_scope_generation import receiver_context
from wallet_gte_local_generation import capture_generation
from wallet_gte_local_pair_capture import validate_pair
from wallet_gte_localized_availability import FLAGS
RAW={2:EXPECTED_RAW,3:'{"generation":3,"scope":"synthetic-local-pair","version":1,"witness":"fixture-local-anchor"}'}
def context_for(g):
    if type(g) is not int or g not in RAW:return None
    return dict(receiver_context(),generation=g)
def write_versioned_anchor(path,g):
    if context_for(g) is None:return False
    raw=RAW[g]
    with closing(sqlite3.connect(path)) as db:
        with db:db.execute("CREATE TABLE anchor_content(content TEXT,digest TEXT)");db.execute("INSERT INTO anchor_content VALUES(?,?)",(raw,digest_text(raw)))
    return True
def read_versioned_anchor(path,expected_generation):
    if context_for(expected_generation) is None:return False
    raw=RAW[expected_generation]
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:rows=db.execute("SELECT content,digest FROM anchor_content").fetchall()
        return rows==[(raw,digest_text(raw))]
    except (ValueError,TypeError,OSError,sqlite3.Error):return False
def project_versioned_anchor(pair,anchor,context,independent_generation):
    out=dict(status="hold",**dict.fromkeys(FLAGS,False));expected=context_for(independent_generation)
    if expected is None or type(context) is not dict or set(context)!=set(expected) or any(type(context[k]) is not type(expected[k]) or context[k]!=expected[k] for k in expected):return out
    row=capture_generation(pair)
    if not read_versioned_anchor(anchor,independent_generation) or type(row) is not tuple or len(row)!=4 or type(row[3]) is not int or row[3]<1 or validate_pair(row[:3],context["recipient_context_digest"])["category"]!="local-pair-capture-match":
        out["status"]="local-evidence-unavailable";return out
    out["status"]="local-observations-match" if row[3]==independent_generation else "local-generation-hold"
    return out
