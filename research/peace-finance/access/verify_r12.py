from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r12_target_mix.json").read_text(encoding="utf-8"))
def read(n,pin):
    r=(h/n).read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==pin
    return json.loads(r)
prior=read("r11_mix_scope.json",p["parent_fixture_blob"]);interval=read("r10_group_mix.json",p["interval_fixture_blob"])
assert prior["rights_held"]==interval["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def calc(a,b,t,scope_a="required-all-in",scope_b="required-all-in"):
    if scope_a!=scope_b or any(len(x)!=2 or any(type(n) is not int or n<=0 for n in x) for x in (a,b,t)):return "held"
    w=F(t[0],sum(t))
    def agg(g):return [g[0][i]*w+g[1][i]*(1-w) for i in (0,1)]
    x,y=agg(interval["a_groups"]),agg(interval["b_groups"])
    return x,y,"b_lower" if y[1]<x[0] else "a_lower" if x[1]<y[0] else "overlap"
out=[calc(p["a"],p["b"],t) for t in p["targets"]]
assert out==[([F(46,10),F(56,10)],[F(32,10),F(42,10)],"b_lower"),([F(4),F(5)],[F(35,10),F(45,10)],"overlap"),([F(34,10),F(44,10)],[F(38,10),F(48,10)],"overlap")]
for b,t,scope in (([None,80],[20,80],"required-all-in"),([0,80],[20,80],"required-all-in"),([80,20],[0,0],"required-all-in"),([80,20],[20,80],"sender-only")):
    assert calc(p["a"],b,t,scope_b=scope)=="held"
print("ACCESS R12: three artificial common targets, only 20/80 strict B lower; four held; no real access.")
