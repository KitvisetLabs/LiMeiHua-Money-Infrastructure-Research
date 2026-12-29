"""Versioned, domain-separated original synthetic commitments; never authority."""
import hashlib,json,hmac
from wallet_receipt_coverage import complete_history_review
_DOMAIN="lmh-wallet-fixture"
_VERSION=1
_HISTORY="f1714f275e8ded25e2f57320538b1e69007c56b50b2cc1d500be4e002a4373ef"
_CANDIDATE="0817d404501cd1572d59275e7cec79fd87654520d4d9147b75f6a18e7674588b"
def versioned_digest(payload,*,domain,role,version):
    return hashlib.sha256(json.dumps({"domain":domain,"payload":payload,"role":role,"version":version},sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")).hexdigest()
def versioned_review(r,history,n,*,coverage,domain,version,history_role="history",candidate_role="candidate"):
    def out(state):return {"state":state,"real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False}
    if type(domain) is not str or domain!=_DOMAIN or type(version) is not int or version!=_VERSION or history_role!="history" or candidate_role!="candidate":return out("commitment-domain-review")
    w,a,c="fixture-wallet","TEST","fixture-context"
    status=complete_history_review(r,w,a,c,history,n,coverage=coverage)
    if status!="fixture-complete-history-review-only":return out(status)
    h={"asset":a,"context":c,"history":history,"wallet":w}
    p={"asset":r.asset,"context":r.context,"event":r.event,"mode":r.mode,"sequence":n,"source":r.source,"status":r.status,"units":r.units,"wallet":r.wallet}
    if not hmac.compare_digest(versioned_digest(h,domain=domain,role=history_role,version=version),_HISTORY):return out("digest-mismatch")
    if not hmac.compare_digest(versioned_digest(p,domain=domain,role=candidate_role,version=version),_CANDIDATE):return out("candidate-commitment-mismatch")
    return out("fixture-versioned-commitment-review-only")
