from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r24_conflicting_evidence.json").read_text(encoding="utf-8"))
r=(h/"r23_evidence_scope.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def reconcile(a,b,scope_a,scope_b):
    if scope_a!=scope_b or scope_a!="toy-target-10/common-exclusion-count":return "held_scope"
    if not a or not b or any(type(x) is not int or not 0<=x<=2 for x in a+b):return "held_invalid"
    shared=set(a)&set(b)
    if not shared:return "held_conflict"
    return F(min(3+c for c in shared),10),F(max(min(6,5+c) for c in shared),10)
s="toy-target-10/common-exclusion-count"
assert reconcile([0,1],[1,2],s,s)==(F(4,10),F(6,10))
assert reconcile([1,2],[1,2],s,s)==(F(4,10),F(6,10))
assert reconcile([0],[2],s,s)=="held_conflict"
assert reconcile([0,1],[1,2],s,"other")=="held_scope"
assert reconcile([],[1],s,s)==reconcile([True],[1],s,s)=="held_invalid"
print("ACCESS R24: intersect compatible scope sets only; disjoint evidence held, no false precision.")
