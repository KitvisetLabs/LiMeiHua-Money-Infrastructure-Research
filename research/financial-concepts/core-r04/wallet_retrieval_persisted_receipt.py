"""Synthetic local SQLite receipt only."""
import json,sqlite3
from wallet_retrieval_frozen_manifest import EXPECTED_DIGEST
from wallet_retrieval_declared_outcome import run_declared,expected_case,result_admitted
def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"))
def write_receipt(path,raw,case,scope,locale,terms):
    request=dict(case=case,scope=scope,locale=locale,terms=terms,source_digest=EXPECTED_DIGEST)
    result=run_declared(raw,case,scope,locale,terms)
    if not result_admitted(case,scope,locale,terms,result):return False
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE receipt(request TEXT NOT NULL,result TEXT NOT NULL)")
        db.execute("INSERT INTO receipt VALUES (?,?)",(canonical(request),canonical(result)))
    db.close()
    return True
def reopen_receipt(path,case,scope,locale,terms):
    hold=dict(category="hold",source_id=None,financial_authority=False,model_executed=False)
    if expected_case(case,scope,locale,terms) is None:return hold
    expected=canonical(dict(case=case,scope=scope,locale=locale,terms=terms,source_digest=EXPECTED_DIGEST))
    try:
        with sqlite3.connect(path) as db:rows=db.execute("SELECT request,result FROM receipt").fetchall()
        db.close()
        if len(rows)!=1 or rows[0][0]!=expected:return hold
        result=json.loads(rows[0][1])
        if canonical(result)!=rows[0][1] or not result_admitted(case,scope,locale,terms,result):return hold
        return result
    except (sqlite3.Error,ValueError,TypeError):return hold
