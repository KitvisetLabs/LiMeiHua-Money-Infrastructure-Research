"""Scoped in-memory synthetic receipt review, no credits or durable event claim."""
from wallet_receipt_fixture import receipt_state
def scoped_receipt_review(r,wallet,asset,context,observations):
    # Local history of (wallet,asset,context,event) tuples; never external data.
    result=receipt_state(r,wallet,asset,frozenset(),context)
    if result!="fixture-receipt-observed":return result
    if type(observations) not in (set,frozenset):return "invalid"
    for entry in observations:
        if type(entry) is not tuple or len(entry)!=4 or not all(type(v) is str for v in entry):return "invalid"
    key=(r.wallet,r.asset,r.context,r.event)
    if key in observations:return "duplicate-observation"
    if any(entry[3]==r.event for entry in observations):return "event-scope-conflict"
    return "fixture-receipt-observed"
