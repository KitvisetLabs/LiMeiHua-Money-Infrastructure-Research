"""Fictional reviewer/intake conflict desk, never real case authority."""
from pathlib import Path
from hashlib import sha1
import json
here=Path(__file__).parent
p=json.loads((here/"r02_fixture.json").read_text())
raw=(here/"r01_fixture.json").read_bytes();assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
assert p["actual_people"]==0 and p["actual_funds"] is p["actual_authority"] is p["empirical_peace"] is None
base=p["request"]
def check(c):
    if not isinstance(c,dict) or set(c)!=set(base) or c.get("case_id")!="toy-r02":return "held_scope"
    if c.get("service_preserved") is not True or type(c.get("review_hours")) is not int or c["review_hours"]!=48:return "held_restriction"
    roles=(c.get("challenged_role"),c.get("independent_reviewer"),c.get("alternate_reviewer"),c.get("intake_role"))
    if any(not isinstance(x,str) or not x for x in roles) or len(set(roles))!=4 or roles!=("decision-A","review-B","review-C","protected-intake"):return "held_conflict"
    if type(c.get("permitted_visibility")) is not list or c["permitted_visibility"]!=["protected-intake","review-B"] or c.get("consent_to_share") is not False:return "held_privacy"
    return "matched_synthetic_only"
assert check(base)=="matched_synthetic_only"
for k,v,w in (("independent_reviewer","decision-A","held_conflict"),("alternate_reviewer","review-B","held_conflict"),("intake_role","decision-A","held_conflict"),("permitted_visibility",["protected-intake","review-B","decision-A"],"held_privacy"),("permitted_visibility",["review-B"],"held_privacy"),("consent_to_share",True,"held_privacy"),("service_preserved",False,"held_restriction"),("review_hours",72,"held_restriction"),("review_hours",True,"held_restriction"),("case_id","other","held_scope")):
    b=dict(base);b[k]=v;assert check(b)==w
print("NONCOERCION R02: independent reviewer, alternate and protected intake; ten held; synthetic only.")
