from pathlib import Path
from hashlib import sha1
import json
here=Path(__file__).parent
p=json.loads((here/"r03_fixture.json").read_text())
raw=(here/"r02_fixture.json").read_bytes()
assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
assert p["actual_people"]==0 and p["actual_funds"] is p["actual_authority"] is p["empirical_peace"] is None
base=p["request"]
def check(c):
    if type(c) is not dict or set(c)!=set(base) or c["case_id"]!="toy-r03":return "held_scope"
    if c["service_preserved"] is not True or type(c["review_hours"]) is not int or c["review_hours"]!=48:return "held_restriction"
    if (c["challenged_role"],c["primary"],c["fallback"],c["intake"])!=("decision-A","review-B","review-C","protected-intake") or c["primary_status"] not in ("unavailable","conflicted"):return "held_conflict"
    if c["visibility"]!=["protected-intake","review-C"]:return "held_privacy"
    if c["scope_change"]!="none" or c["consent"] not in ("silence","withdrawn","declined"):return "held_new_review"
    return "matched_synthetic_only"
assert check(base)=="matched_synthetic_only"
for key,value in (("primary_status","conflicted"),("consent","withdrawn"),("consent","declined")):
    c=dict(base);c[key]=value;assert check(c)=="matched_synthetic_only"
for key,value,expected in (("fallback","decision-A","held_conflict"),("fallback","review-B","held_conflict"),("primary_status","available","held_conflict"),("visibility",["protected-intake","decision-A"],"held_privacy"),("visibility",["protected-intake","review-C","review-B"],"held_privacy"),("scope_change","external","held_new_review"),("consent",True,"held_new_review"),("consent","implied","held_new_review"),("service_preserved",False,"held_restriction"),("review_hours",72,"held_restriction"),("review_hours",True,"held_restriction")):
    c=dict(base);c[key]=value;assert check(c)==expected
print("NONCOERCION R03: independent fallback; silence/withdrawal/decline do not extend scope; eleven held.")
