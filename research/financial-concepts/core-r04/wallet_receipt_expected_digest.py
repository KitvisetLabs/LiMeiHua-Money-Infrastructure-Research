"""Synthetic independent expected-history digest comparison; no signature or authority."""
import hashlib,json,hmac,re
from wallet_receipt_coverage import complete_history_review
def fixture_history_digest(history,wallet,asset,context):
    return hashlib.sha256(json.dumps({"history":history,"wallet":wallet,"asset":asset,"context":context},sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")).hexdigest()
def expected_history_review(r,wallet,asset,context,history,sequence,*,coverage,expected_digest):
    def out(state):return {"state":state,"real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False}
    status=complete_history_review(r,wallet,asset,context,history,sequence,coverage=coverage)
    if status!="fixture-complete-history-review-only":return out(status)
    if type(expected_digest) is not str or re.fullmatch(r"[0-9a-f]{64}",expected_digest) is None:return out("digest-unavailable")
    digest=fixture_history_digest(history,wallet,asset,context)
    if not hmac.compare_digest(digest,expected_digest):return out("digest-mismatch")
    return out("fixture-digest-review-only")
