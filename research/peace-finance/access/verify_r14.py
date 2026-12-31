from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r14_unobserved_bounds.json").read_text(encoding="utf-8"))
def read(n,pin):
    r=(h/n).read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==pin
    return json.loads(r)
prior=read("r13_target_sensitivity.json",p["parent_fixture_blob"]);interval=read("r10_group_mix.json",p["interval_fixture_blob"])
assert prior["rights_held"]==interval["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def bounds(w,assumption):
    assert 0<w<1
    x=interval["a_groups"][0];y=interval["a_groups"][1]
    b0,b1=interval["b_groups"]
    a=[x[i]*w+y[i]*(1-w) for i in (0,1)]
    if assumption is None:return a,[b0[0]*w,None],"held_unbounded"
    if len(assumption)!=2 or any(type(k) is not int or k<0 for k in assumption) or assumption[0]>assumption[1]:return a,None,"held_invalid"
    b=[b0[i]*w+assumption[i]*(1-w) for i in (0,1)]
    return a,b,"b_lower" if b[1]<a[0] else "a_lower" if a[1]<b[0] else "held_overlap"
assert bounds(F(1,5),None)==([F(46,10),F(56,10)],[F(4,5),None],"held_unbounded")
assert bounds(F(1,5),p["synthetic_missing_stratum"])==([F(46,10),F(56,10)],[F(4,5),F(9)],"held_overlap")
assert bounds(F(1,2),p["synthetic_missing_stratum"])==([F(4),F(5)],[F(2),F(15,2)],"held_overlap")
assert bounds(F(1,5),[10,0])[2]=="held_invalid"
print("ACCESS R14: hypothetical finite missing-stratum ceiling still overlap, unbounded and invalid held.")
