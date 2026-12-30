"""Single local DB fixture capture, never global current authority."""
import sqlite3,json
from pathlib import Path
from contextlib import closing
from wallet_retrieval_persisted_receipt import canonical
from wallet_gte_selection_receipt import expected_receipt,PURPOSE
from wallet_gte_selection_recipient import expected_context
from wallet_gte_recipient_envelope import digest
from wallet_gte_selection_frozen_digest import validate_selection_text
def write_pair(path):
    context=expected_context();selection=expected_receipt()
    with closing(sqlite3.connect(path)) as db:
        with db:
            db.execute("CREATE TABLE envelope(content TEXT,digest TEXT)")
            db.execute("CREATE TABLE selection(content TEXT)")
            db.execute("INSERT INTO envelope VALUES (?,?)",(canonical(context),digest(context)))
            db.execute("INSERT INTO selection VALUES (?)",(canonical(selection),))
def capture_pair(path):
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            db.execute("BEGIN")
            rows=db.execute("SELECT envelope.content,envelope.digest,selection.content FROM envelope CROSS JOIN selection").fetchall()
            db.rollback()
            return rows[0] if len(rows)==1 else None
    except (sqlite3.Error,ValueError,TypeError,OSError):return None
def validate_pair(row,expected_digest):
    out=dict(category="hold",local_pair_single_capture=False,global_current_verified=False,financial_authority=False,recipient_authenticated=False,model_executed=False,rights_verified=False,artifact_bytes_verified=False)
    if type(row) is not tuple or len(row)!=3 or any(type(x) is not str for x in row):return out
    content,stored,selection=row
    try:ctx=json.loads(content)
    except (ValueError,TypeError):return out
    if canonical(ctx)!=content or ctx!=expected_context() or stored!=expected_digest or digest(ctx)!=expected_digest:return out
    if validate_selection_text(selection,PURPOSE)["category"]!="metadata-selection-only":return out
    out.update(category="local-pair-capture-match",local_pair_single_capture=True)
    return out
