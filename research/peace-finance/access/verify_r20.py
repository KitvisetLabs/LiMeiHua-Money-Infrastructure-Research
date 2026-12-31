from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r20_asymmetric_exclusion.json").read_text(encoding="utf-8"))
r=(h/"r19_exclusion_overlap.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def bound(n,a,b,ea,eb,c):
    if any(type(x) is not int or x<0 for x in (n,a,b,ea,eb,c)) or n<=0 or c>min(ea,eb) or ea+eb-c>n or a>n-ea or b>n-eb:return "held"
    return F(max(0,a+b-(n-c)),n),F(min(a,b,n-ea-eb+c),n)
assert bound(10,6,7,3,2,1)==(F(4,10),F(6,10))
assert bound(10,6,7,3,2,2)==(F(5,10),F(6,10))
assert bound(10,6,7,3,2,None)==bound(10,6,7,3,2,3)=="held"
universe=set(range(10));ea={0,1,2};eb={2,3}
observed=[len(set(a)&set(b)) for a in combinations(universe-ea,6) for b in combinations(universe-eb,7)]
assert (min(observed),max(observed))==(4,6)
print("ACCESS R20 asymmetric excluded3/2, common1 -> overlap4–6/10, common2 ->5–6/10.")
