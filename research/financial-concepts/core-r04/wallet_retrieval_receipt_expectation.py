"""Synthetic receipt independent expected content snapshot, no external provenance."""
import hashlib,json,sqlite3
from wallet_retrieval_persisted_receipt import canonical,reopen_receipt
from wallet_retrieval_frozen_manifest import EXPECTED_DIGEST
from wallet_retrieval_declared_outcome import expected_case
def digest_pair(request,result):
    return hashlib.sha256(canonical([request,result]).encode("utf-8")).hexdigest()
def expected_receipt_digest(case,scope,locale,terms):
    outcome=expected_case(case,scope,locale,terms)
    if outcome is None:return None
    request=dict(case=case,scope=scope,locale=locale,terms=terms,source_digest=EXPECTED_DIGEST)
    return digest_pair(canonical(request),canonical(outcome))
def read_pair_digest(path):
    try:
        with sqlite3.connect(path) as db:rows=db.execute("SELECT request,result FROM receipt").fetchall()
        db.close()
    except sqlite3.Error:return None
    if len(rows)!=1:return None
    return digest_pair(*rows[0])
def receipt_digest_matches(path,case,scope,locale,terms):
    expected=expected_receipt_digest(case,scope,locale,terms)
    return expected is not None and read_pair_digest(path)==expected
