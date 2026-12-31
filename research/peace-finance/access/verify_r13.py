from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r13_target_sensitivity.json").read_text(encoding="utf-8"))
def read(n,pin):
    r=(h/n).read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==pin
    return json.loads(r)
prior=read("r12_target_mix.json",p["parent_fixture_blob"]);interval=read("r10_group_mix.json",p["interval_fixture_blob"])
assert prior["rights_held"]==interval["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def calc(a,b,w):
    if any(type(n) is not int or n<=0 for n in a+b) or not 0<w<1:return "held"
    def agg(g):return [g[0][i]*w+g[1][i]*(1-w) for i in (0,1)]
    x,y=agg(interval["a_groups"]),agg(interval["b_groups"])
    return "b_lower" if y[1]<x[0] else "a_lower" if x[1]<y[0] else "overlap"
# A lower=5-2w, B upper=4+w, so B lower strictly only w<1/3.
assert [calc(prior["a"],prior["b"],w) for w in (F(1,4),F(1,3),F(2,5),F(3,4))]==["b_lower","overlap","overlap","overlap"]
assert all(calc(prior["a"],prior["b"],F(i,100))==("b_lower" if 3*i<100 else "overlap") for i in range(1,100))
assert calc([0,100],prior["b"],F(1,4))==calc(prior["a"],[100,None],F(1,4))=="held"
print("ACCESS R13: strict B lower only at target weight w<1/3; 99-grid exact; absent and unknown strata held.")
