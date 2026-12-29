"""Independent synthetic evidence-class comparison, no protocol or identity bridge."""
from fixture_store_status import render_store_status
def compare_review(ledger,peer,*,expected_context):
    # Exact fixture-only context labels, not accounts, keys, or network identifiers.
    def out(state):return {"state":state,"real_transfer":False,"identity_verified":False,"retry_authorized":False,"peer_authenticated":False}
    if type(expected_context) is not str or expected_context not in ("fixture-review-a","fixture-review-b"):return out("hold")
    if type(peer) is not dict or set(peer)!={"context","state","synthetic_only","authenticated"}:return out("hold")
    if peer["context"]!=expected_context or peer["state"]!="review_only" or peer["synthetic_only"] is not True or peer["authenticated"] is not False:return out("hold")
    if type(ledger) is not dict or set(ledger)!={"context","audit"} or ledger["context"]!=expected_context:return out("hold")
    if render_store_status(ledger["audit"],"en")["state"]!="fixture-shape-consistent":return out("hold")
    return out("comparative-review-only")
