"""Local tabletop arithmetic, fail-closed appeal workflow, privacy threshold."""
from fractions import Fraction as F
from pathlib import Path
import json
p=json.loads(Path(__file__).with_name("r04_tabletop.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_appeals"] is p["actual_finance"] is p["peace_effect"] is None
def bounds(g):
    n=g["eligible"];r=g["resolved"];u=g["unresolved"];a=g["pending"];b=g["unknown"]
    if type(n) is not int or n<=0 or any(type(x) is not int or x<0 for x in (r,u,a,b)) or sum((r,u,a,b))!=n:return None
    return (F(r*100,n),F((r+a+b)*100,n),F(r,r+u) if r+u else None)
for g,o in zip(p["synthetic_groups"],p["expected"]):
    lo,hi,c=bounds(g)
    assert (lo,hi)==(o["lower_pct"],o["upper_pct"])
    assert c==(F(o["complete_case_pct"],100) if "complete_case_pct" in o else F(o["complete_case_fraction"]))
assert bounds(dict(eligible=0,resolved=0,unresolved=0,pending=0,unknown=0)) is None
assert bounds(dict(eligible=5,resolved=1,unresolved=1,pending=1,unknown=1)) is None
keys=("received","reviewer_independent","accessible","nonretaliation","notice","remedy_verified")
def gate(c):return "toy_resolved" if all(c.get(k) is True for k in keys) else "held"
out=[gate(c) for c in p["workflow_cases"]]
assert out==[c["expected"] for c in p["workflow_cases"]]==["toy_resolved"]+["held"]*6
for k in keys:
    for v in (False,None,1,"true"):
        c=dict.fromkeys(keys,True);c[k]=v;assert gate(c)=="held"
z=p["privacy_fixture"];assert ["suppress" if n<z["minimum_cell"] else "eligible_for_review" for n in z["counts"]]==z["expected"]
print("R04: overlapping bounds 60–80/50–90, 6 held appeals, 24 strict controls, 3 privacy suppressions; no actual study.")
