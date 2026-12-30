"""Frozen synthetic fixture pin; no external provenance."""
from wallet_retrieval_raw_manifest import evaluate_raw
EXPECTED_DIGEST="c3400199f9d6a545ee5c131531c327b3b4eb649e878a915880637ed7487485ca"
def evaluate_frozen(raw,scope,locale,terms):
    return evaluate_raw(raw,EXPECTED_DIGEST,scope,locale,terms)
