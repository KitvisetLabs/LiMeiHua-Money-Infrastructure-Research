"""Validate one local SQLite capture, not durable current authority."""
import sqlite3,json
from wallet_retrieval_persisted_receipt import canonical
from wallet_retrieval_receipt_expectation import digest_pair,expected_receipt_digest
from wallet_retrieval_declared_outcome import result_admitted
def capture(path):
    try:
        with sqlite3.connect(path) as db:rows=db.execute("SELECT request,result FROM receipt").fetchall()
        db.close()
        return rows[0] if len(rows)==1 else None
    except sqlite3.Error:return None
def validate_capture(row,case,scope,locale,terms):
    hold=dict(category="hold",source_id=None,financial_authority=False,model_executed=False)
    expected=expected_receipt_digest(case,scope,locale,terms)
    if expected is None or type(row) is not tuple or len(row)!=2 or any(type(x) is not str for x in row) or digest_pair(*row)!=expected:return hold
    try:result=json.loads(row[1])
    except (ValueError,TypeError):return hold
    return result if canonical(result)==row[1] and result_admitted(case,scope,locale,terms,result) else hold
