from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r22_relation_uncertainty.json").read_text(encoding="utf-8"))
r=(h/"r21_exclusion_relation.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def bound(candidates,same_target):
    if not same_target or type(candidates) is not list or not candidates or any(type(c) is not int or not 0<=c<=2 for c in candidates):return "held"
    vals=[(max(0,6+7-(10-c)),min(6,7,10-3-2+c)) for c in candidates]
    return F(min(a for a,b in vals),10),F(max(b for a,b in vals),10)
assert bound([0,1,2],True)==(F(3,10),F(6,10))
assert bound([1,2],True)==(F(4,10),F(6,10))
assert bound([0,1],True)==(F(3,10),F(6,10))
assert bound([2],True)==(F(5,10),F(6,10))
assert bound([],True)==bound([3],True)==bound([1,2],False)=="held"
print("ACCESS R22: possible relation set uncertainty; at least one common exclusion improves lower3/10 to4/10.")
