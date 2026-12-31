from pathlib import Path
from fractions import Fraction as F
import json
p=json.loads(Path(__file__).with_name("r04_stages.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["empirical_peace_effect"] is None
ids=p["eligible_ids"]
assert len(ids)==len(set(ids)) and [r["id"] for r in p["records"]]==ids
def check(r):
    s=r["stages"];k=[x[1] for x in s];want=["init","credit","usable"]
    if any(x[0]!=r["id"] for x in s) or len(k)!=len(set(k)) or any(x not in want for x in k):return "held_scope"
    if len(k)<3:return "held_missing"
    if k!=want:return "held_scope"
    t=[x[2] for x in s]
    if any(type(x) is not int or x<0 for x in t) or not t[0]<=t[1]<=t[2]:return "held_scope"
    return "usable_toy" if t[2]-t[0]<=p["deadline"] else "late_toy"
out=[check(r) for r in p["records"]]
assert out==[r["expected"] for r in p["records"]]
a=out.count("usable_toy");b=out.count("late_toy");c=len(ids)-a-b
e=p["expected_bounds"]
assert [a,b,c]==[e["known_usable"],e["known_late"],e["unknown_or_held"]]
assert F(a,len(ids))==F(e["lower_fraction"]) and F(a+c,len(ids))==F(e["upper_fraction"])
print("ACCESS R04: 6 unique toy attempts, one usable/one late/four held, bounds1/6–5/6; no actual access.")
