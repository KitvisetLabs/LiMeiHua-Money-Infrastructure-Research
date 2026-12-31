from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r19_exclusion_overlap.json").read_text(encoding="utf-8"))
r=(h/"r18_shared_coverage_bound.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def shared(n,a,b,excluded,same_target=True):
    if not same_target or any(type(x) is not int or x<0 for x in (n,a,b,excluded)) or n<=0 or excluded>n or max(a,b)>n-excluded:return "held"
    return F(max(0,a+b-(n-excluded)),n),F(min(a,b),n)
assert shared(10,6,7,0)==(F(3,10),F(6,10))
assert shared(10,6,7,2)==(F(1,2),F(6,10))
u=set(range(8));a=set(range(6))
obs=[len(a&set(b)) for b in combinations(u,7)]
assert (min(obs),max(obs))==(5,6)
assert shared(10,6,7,None)==shared(10,6,7,4)==shared(10,6,7,2,False)=="held"
print("ACCESS R19: known common excluded2/10 raises overlap lower3/10 to5/10; max6/10.")
