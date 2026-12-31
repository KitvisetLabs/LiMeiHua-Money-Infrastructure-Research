from pathlib import Path
from fractions import Fraction as F
import hashlib,json
here=Path(__file__).parent
p=json.loads((here/"r10_group_mix.json").read_text(encoding="utf-8"))
raw=(here/"r09_interval_comparisons.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
assert json.loads(raw)["rights_held"]==p["rights_held"]
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def interval(g,w):return [(F(g[0][i])*w+F(g[1][i])*(100-w))/100 for i in (0,1)]
def rank(a,b):
    if a[1]<b[0]:return "toy_a_lower"
    if b[1]<a[0]:return "toy_b_lower"
    return "held_overlap"
for e in p["expected"]:
    a=interval(p["a_groups"],e["weight"]);b=interval(p["b_groups"],e["weight"])
    assert [a,b]==[[F(str(v)) for v in e[k]] for k in ("a","b")]
    assert rank(a,b)==e["rank"]
w=p["widen_case"];a=interval(p["a_groups"],w["weight"]);b=interval(p["b_groups"],w["weight"])
b[1]+=w["b_high_plus"];assert rank(a,b)==w["expected"]
print("ACCESS R10: one strict toy interval ordering at20%, overlap at50/80 or widened bound; rights unchanged.")
