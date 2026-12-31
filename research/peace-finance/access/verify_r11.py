from pathlib import Path
from fractions import Fraction as F
import hashlib,json
here=Path(__file__).parent
p=json.loads((here/"r11_mix_scope.json").read_text(encoding="utf-8"))
raw=(here/"r10_group_mix.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(raw);assert prior["rights_held"]==p["rights_held"]
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def check(c):
    a,b=c["a"],c["b"]
    if c["a_scope"]!=c["b_scope"]:return "held_scope"
    if any(type(x) is not int or x<0 for x in a+b) or sum(a)<=0 or sum(a)!=sum(b):return "held_denominator"
    if a!=b:return "held_mix"
    w=F(a[0],sum(a))
    def agg(g):return [g[0][i]*w+g[1][i]*(1-w) for i in (0,1)]
    x,y=agg(prior["a_groups"]),agg(prior["b_groups"])
    if y[1]<x[0]:return "toy_b_lower"
    if x[1]<y[0]:return "toy_a_lower"
    return "held_overlap"
out=[check(c) for c in p["cases"]]
assert out==[c["expected"] for c in p["cases"]] and sum(x.startswith("held") for x in out)==5
print("ACCESS R11: one fictional common denominator comparison, five held, rights unchanged.")
