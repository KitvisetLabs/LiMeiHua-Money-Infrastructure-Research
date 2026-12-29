"""Strict synthetic fixture key namespace, not an identity/authentication scheme."""
import re
from datetime import date
def fixture_key(value,prefix):
    if not isinstance(value,str) or not value.startswith(prefix):return False
    suffix=value[len(prefix):]
    return re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",suffix) is not None
def fixture_claim_keys(campaign,subject,proof):
    return all(fixture_key(x,p) for x,p in ((campaign,"campaign-fixture-"),(subject,"subject-fixture-"),(proof,"proof-fixture-")))

def fixture_period_key(value):
    """Syntax check only; cannot establish policy cadence or eligibility."""
    if not isinstance(value,str):return False
    if value=="once":return True
    if value.startswith(("weekly:","biweekly:")):
        value=value.split(":",1)[1]
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",value):return False
    elif re.fullmatch(r"[0-9]{4}-[0-9]{2}",value):
        value+="-01"
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}",value):return False
    try:date.fromisoformat(value)
    except ValueError:return False
    return True
