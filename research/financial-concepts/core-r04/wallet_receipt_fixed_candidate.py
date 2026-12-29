"""Fixed synthetic candidate commitment in addition to fixed history; review only."""
import hashlib,json,hmac
from wallet_receipt_fixed_commitment import fixed_fixture_review
_EXPECTED_CANDIDATE="d583e4354f34643554ff58c45c79714d6423f90fb1d7ecd27b4c818a80b8e080"
def candidate_digest(r,n):
    return hashlib.sha256(json.dumps({"asset":r.asset,"context":r.context,"event":r.event,"mode":r.mode,"sequence":n,"source":r.source,"status":r.status,"units":r.units,"wallet":r.wallet},sort_keys=True,separators=(",",":"),ensure_ascii=True).encode("ascii")).hexdigest()
def fixed_candidate_review(r,history,sequence,*,coverage):
    out=fixed_fixture_review(r,history,sequence,coverage=coverage)
    if out["state"]!="fixture-digest-review-only":return out
    if not hmac.compare_digest(candidate_digest(r,sequence),_EXPECTED_CANDIDATE):
        out["state"]="candidate-commitment-mismatch"
    else:out["state"]="fixture-history-and-candidate-review-only"
    return out
