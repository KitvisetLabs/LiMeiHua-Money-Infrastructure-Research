from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r15_common_support.json").read_text(encoding="utf-8"))
def read(n,pin):
    r=(h/n).read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==pin
    return json.loads(r)
prior=read("r14_unobserved_bounds.json",p["parent_fixture_blob"]);interval=read("r10_group_mix.json",p["interval_fixture_blob"])
assert prior["rights_held"]==interval["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def support(a,b,t,scope_a="required-all-in",scope_b="required-all-in"):
    if scope_a!=scope_b or any(type(n) is not int or n<0 for n in a+b+t) or sum(t)<=0:return "held"
    ids=[i for i in range(2) if a[i]>0 and b[i]>0 and t[i]>0]
    mass=sum(t[i] for i in ids)
    if not mass:return "held"
    def agg(g):return [sum(F(t[i],mass)*g[i][k] for i in ids) for k in (0,1)]
    x,y=agg(interval["a_groups"]),agg(interval["b_groups"])
    return ids,F(mass,sum(t)),x,y,"partial_only" if mass<sum(t) else "full_toy"
assert support(p["a"],p["b"],p["target"])==([0],F(1,5),[F(3),F(4)],[F(4),F(5)],"partial_only")
assert support(p["a"],[80,20],p["target"])[1:]==(F(1),[F(46,10),F(56,10)],[F(32,10),F(42,10)],"full_toy")
assert support([0,80],p["b"],p["target"])==support(p["a"],[None,0],p["target"])==support(p["a"],p["b"],p["target"],scope_b="sender-only")=="held"
print("ACCESS R15: common support only G1, 20% target covered; equal boundary overlap; full target unknown.")
