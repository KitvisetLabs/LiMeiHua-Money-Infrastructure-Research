"""Fixed two-declaration synthetic sample pair; not a temporal record."""
from hashlib import sha256
from wallet_gte_public_serialization import encode
from wallet_gte_receipt_observed_set import hexpin
from wallet_gte_receipt_policy_review_sample_declaration import check_declaration
def sample_pair(pins,review_digest):
    return encode({"scope":"synthetic-declaration-pair","review_set_digest":review_digest,"samples":[{"index":i,"digest":p} for i,p in enumerate(pins,1)]})
def check_pair(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata_pair,raw_declarations,declaration_pins,raw_pair,expected_pair_digest):
    hold={"declared_observed_set_match":False,"continuity_verified":False}
    if any(type(a) is not list or len(a)!=2 for a in (metadata_pair,raw_declarations,declaration_pins)):return hold
    if not all(hexpin(v) for v in declaration_pins) or declaration_pins[0]==declaration_pins[1] or not hexpin(expected_reviews_digest) or not hexpin(expected_pair_digest):return hold
    if type(raw_pair) is not bytes or len(raw_pair)>512 or sha256(raw_pair).hexdigest()!=expected_pair_digest or raw_pair!=sample_pair(declaration_pins,expected_reviews_digest):return hold
    results=[]
    for i,(metadata,raw,dig) in enumerate(zip(metadata_pair,raw_declarations,declaration_pins),1):
        result=check_declaration(observed,raw_expected,expected_digest,manifest_digest,raw_reports,raw_policy,expected_policy_digest,paths,pins,raw_reviews,expected_reviews_digest,metadata,i,i,raw,dig)
        if not result["declared_observed_set_match"]:return hold
        results.append(result)
    if results[0]!=results[1]:return hold
    return dict(results[0],synthetic_declaration_pair_match=True)
