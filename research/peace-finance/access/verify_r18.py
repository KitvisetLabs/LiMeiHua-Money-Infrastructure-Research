from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r18_shared_coverage_bound.json").read_text(encoding="utf-8"))
r=(h/"r17_coverage_comparability.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def overlap(a,b,same_target):
    if not same_target or any(v is None or len(v)!=2 or any(x is None for x in v) or not 0<=v[0]<=v[1]<=1 for v in (a,b)):return "held"
    return max(F(0),a[0]+b[0]-1),min(a[1],b[1])
assert overlap((F(1,5),F(2,5)),(F(1,5),F(2,5)),True)==(F(0),F(2,5))
assert overlap((F(3,5),F(4,5)),(F(7,10),F(9,10)),True)==(F(3,10),F(4,5))
assert overlap((F(1),F(1)),(F(1),F(1)),True)==(F(1),F(1))
assert overlap((F(3,5),F(4,5)),None,True)==overlap((F(3,5),F(4,5)),(F(7,10),F(9,10)),False)=="held"
# Exact finite-set witnesses for bounds .3 and .8 among ten artificial positions.
a=set(range(6));b=set(range(3,10));assert len(a&b)==3
a=set(range(8));b=set(range(9));assert len(a&b)==8
print("ACCESS R18: shared overlap 0–40% for 20–40% marginals; 30–80% for larger marginals.")
