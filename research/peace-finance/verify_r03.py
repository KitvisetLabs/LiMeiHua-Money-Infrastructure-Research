"""Reproduce missingness bounds and draft protocol gate fixtures only."""
from pathlib import Path
from fractions import Fraction as F
import json
p=json.loads(Path(__file__).with_name("r03_protocol.json").read_text(encoding="utf-8"))
keys=p["required_gates"]
assert len(keys)==8 and all(v is None for v in p["actual_reviews"].values())
assert p["actual_participants"]==0 and p["actual_human_research_authorized"] is False
assert p["actual_payment"] is p["actual_peace_effect"] is None
def gate(c):
    good=all(c["gates"].get(k) is True for k in keys)
    return "desk_check_only" if good and c.get("reviewer_independent") is True and c.get("withdrawal_penalty") is False else "held"
assert [gate(c) for c in p["cases"]]==[c["expected"] for c in p["cases"]]
assert [gate(c) for c in p["cases"]].count("held")==11
for k in keys:
    for wrong in (False,None,1,"true"):
        c={"gates":dict.fromkeys(keys,True),"reviewer_independent":True,"withdrawal_penalty":False}
        c["gates"][k]=wrong;assert gate(c)=="held"
t=p["toy_missing"];n=t["eligible"];s=t["known_success"];m=t["missing"];f=t["known_failure"]
assert s+f+m==n
assert F(s*100,n)==t["lower_pct"] and F((s+m)*100,n)==t["upper_pct"]
assert F(s*100,s+f)==t["complete_case_pct"]
print("R03: 12 protocol examples, 11 held, 32 strict gate controls, 72–82% toy bounds; no real study authorization.")
