"""Local metadata presentation context receipt; not authenticated actor."""
import hashlib,json,sqlite3
from contextlib import closing
from pathlib import Path
from wallet_retrieval_persisted_receipt import canonical
from wallet_gte_selection_recipient import expected_context
def digest(context):
    return hashlib.sha256(canonical(context).encode()).hexdigest()
def write_envelope(path,context):
    if context!=expected_context():return False
    with closing(sqlite3.connect(path)) as db:
        with db:
            db.execute("CREATE TABLE envelope(content TEXT NOT NULL,digest TEXT NOT NULL)")
            db.execute("INSERT INTO envelope VALUES (?,?)",(canonical(context),digest(context)))
    return True
def read_envelope(path,independent_digest):
    out=dict(category="hold",recipient_authenticated=False,artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:rows=db.execute("SELECT content,digest FROM envelope").fetchall()
        if len(rows)!=1:return out
        content,stored=rows[0];context=json.loads(content)
        if canonical(context)!=content or context!=expected_context() or stored!=independent_digest or digest(context)!=independent_digest:return out
    except (sqlite3.Error,ValueError,TypeError,OSError):return out
    out["category"]="synthetic-envelope-match"
    return out
