"""Read-only synthetic wallet evidence, never addresses, balances or transactions."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Receipt:
    mode: str
    wallet: str
    event: str
    asset: str
    units: int
    source: str
    status: str
    context: str

def receipt_state(r, wallet, asset, seen, expected_context="fixture-context"):
    if r.mode != "fixture" or not wallet.startswith("fixture-"):
        return "unsupported"
    if r.wallet != wallet or r.asset != asset or r.context != expected_context:
        return "scope-mismatch"
    if type(r.units) is not int or r.units <= 0 or not r.event.startswith("fixture-"):
        return "invalid"
    if r.event in seen:
        return "duplicate-observation"
    if r.source != "independent-fixture":
        return "unverified"
    if r.status != "observed":
        return "pending-review"
    return "fixture-receipt-observed"
