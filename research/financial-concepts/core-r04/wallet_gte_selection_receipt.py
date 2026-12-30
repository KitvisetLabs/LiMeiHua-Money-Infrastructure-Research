"""Synthetic selection receipt, metadata only, no run or rights authority."""
import json,sqlite3
from contextlib import closing
from pathlib import Path
from wallet_gte_pointer_pair_gate import REVISION,EXPECTED,pointer_pair_status
from wallet_retrieval_persisted_receipt import canonical
MODEL="Alibaba-NLP/gte-multilingual-base"
PURPOSE="offline-retrieval-comparator-metadata-only"
def expected_receipt():
    entries=[dict(path=p,sha256=d,size=s) for p,(d,s) in sorted(EXPECTED.items())]
    return dict(model=MODEL,revision=REVISION,purpose=PURPOSE,entries=entries,license_label="apache-2.0",license_notice_status="unavailable",artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
def receipt_matches(record):
    expected=expected_receipt()
    if type(record) is not dict or set(record)!=set(expected) or canonical(record)!=canonical(expected):return False
    return pointer_pair_status(record["revision"],record["entries"])["category"]=="publisher-pointer-metadata-match"
def write_selection(path,record):
    if not receipt_matches(record):return False
    with closing(sqlite3.connect(path)) as db:
        with db:
            db.execute("CREATE TABLE selection(content TEXT NOT NULL)")
            db.execute("INSERT INTO selection VALUES (?)",(canonical(record),))
    return True
def read_selection(path,expected_purpose):
    out=dict(category="hold",artifact_bytes_verified=False,rights_verified=False,model_executed=False,financial_authority=False)
    if expected_purpose!=PURPOSE:return out
    try:
        uri=Path(path).resolve().as_uri()+"?mode=ro"
        with closing(sqlite3.connect(uri,uri=True)) as db:rows=db.execute("SELECT content FROM selection").fetchall()
        if len(rows)!=1:return out
        record=json.loads(rows[0][0])
        if canonical(record)!=rows[0][0] or not receipt_matches(record):return out
    except (sqlite3.Error,ValueError,TypeError,OSError):return out
    out["category"]="metadata-selection-only"
    return out
