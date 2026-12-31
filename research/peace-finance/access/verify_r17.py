from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r17_coverage_comparability.json").read_text(encoding="utf-8"))
r=(h/"r16_coverage_uncertainty.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def compare(a,b,scope_a,scope_b,target_a,target_b):
    if scope_a!=scope_b or target_a!=target_b:return "held_scope"
    if any(z is None or len(z)!=2 or any(v is None for v in z) or not 0<=z[0]<=z[1]<=1 for z in (a,b)):return "held_unknown"
    if a==b==(F(1),F(1)):return "full_toy_scope"
    if a!=b:return "held_coverage_mismatch"
    return "partial_scope_only"
q=tuple(F(*x) for x in prior["group_share_bounds"])
def run(a,b,sa="G1",sb="G1",ta="target-1",tb="target-1"):return compare(a,b,sa,sb,ta,tb)
assert run(q,q)=="partial_scope_only"
assert run((F(1),F(1)),(F(1),F(1)))=="full_toy_scope"
assert run(q,None)==run(q,(F(1,5),None))=="held_unknown"
assert run(q,(F(1,4),F(2,5)))=="held_coverage_mismatch"
assert run(q,q,sb="G2")==run(q,q,tb="target-2")=="held_scope"
print("ACCESS R17: equal coverage interval partial scope only; five unknown/mismatch holds.")
