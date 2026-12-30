"""Fixed local metadata-only receipt digest, not external provenance."""
import hashlib,json,sqlite3
from contextlib import closing
from pathlib import Path
from wallet_gte_selection_receipt import PURPOSE,receipt_matches
EXPECTED_SELECTION_DIGEST="7a72d9abe8c5cb3194e7fa9a32ee23ff12777309c005c1346263b69ce9abf47b"
def validate_selection_text(text,purpose):
    out=dict(category="hold",artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
    if type(text) is not str or purpose!=PURPOSE or hashlib.sha256(text.encode("utf-8")).hexdigest()!=EXPECTED_SELECTION_DIGEST:return out
    try:record=json.loads(text)
    except (ValueError,TypeError):return out
    if not receipt_matches(record):return out
    out["category"]="metadata-selection-only"
    return out
def read_frozen_selection(path,purpose):
    text=None
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            rows=db.execute("SELECT content FROM selection").fetchall()
            if len(rows)==1:text=rows[0][0]
    except (sqlite3.Error,ValueError,TypeError,OSError):pass
    return validate_selection_text(text,purpose)
