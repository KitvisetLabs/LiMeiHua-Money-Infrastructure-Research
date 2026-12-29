"""Strict synthetic fixture key namespace, not an identity/authentication scheme."""
import re
def fixture_key(value,prefix):
    if not isinstance(value,str) or not value.startswith(prefix):return False
    suffix=value[len(prefix):]
    return re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",suffix) is not None
def fixture_claim_keys(campaign,subject,proof):
    return all(fixture_key(x,p) for x,p in ((campaign,"campaign-fixture-"),(subject,"subject-fixture-"),(proof,"proof-fixture-")))
