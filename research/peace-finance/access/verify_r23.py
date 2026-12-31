from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r23_evidence_scope.json").read_text(encoding="utf-8"))
r=(h/"r22_relation_uncertainty.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def refine(candidates,target,scope,source):
    if target!="toy-target-10" or scope!="common-exclusion-count" or source!=p["parent_fixture_blob"]:return "held_scope"
    if not candidates or any(type(c) is not int or not 0<=c<=2 for c in candidates):return "held_relation"
    vals=[(max(0,3+c),min(6,5+c)) for c in candidates]
    return F(min(a for a,b in vals),10),F(max(b for a,b in vals),10)
def run(c,t="toy-target-10",s="common-exclusion-count",src=p["parent_fixture_blob"]):return refine(c,t,s,src)
assert run([0,1,2])==(F(3,10),F(6,10))
assert run([1,2])==(F(4,10),F(6,10))
assert run([2])==(F(5,10),F(6,10))
assert run([2],t="other")==run([2],s="marginal-only")==run([2],src="wrong")=="held_scope"
assert run([])==run([True])=="held_relation"
print("ACCESS R23: same scoped source only refinement; five adverse holds, no real outcome.")
