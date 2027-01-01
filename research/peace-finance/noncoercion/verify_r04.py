from pathlib import Path
from hashlib import sha1,sha256
import json
here=Path(__file__).parent
p=json.loads((here/"r04_fixture.json").read_text())
raw=(here/"r03_fixture.json").read_bytes()
assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
assert p["actual_people"]==0 and p["actual_funds"] is p["actual_authority"] is p["empirical_peace"] is None
base=p["request"]
def enc(c):return json.dumps(c,sort_keys=True,separators=(",",":")).encode()
def digest(c):return sha256(enc(c)).hexdigest()
want=digest(base)
def check(c,pin):
    if type(c) is not dict or set(c)!=set(base) or digest(c)!=pin:return "held_scope"
    if c["service_preserved"] is not True or type(c["review_hours"]) is not int or c["review_hours"]!=48:return "held_restriction"
    if c["receipt_role"]!="protected-intake" or c["review_role"]!="review-C" or c["visibility"]!=["protected-intake","review-C"]:return "held_privacy"
    if type(c["revision"]) is not int or c["revision"]!=2 or c["case_id"]!="toy-r03" or c["consent"]!="withdrawn" or c["scope_change"]!="none" or c["actual_notice_sent"] is not None or pin!=want:return "held_scope"
    return "matched_synthetic_only"
assert check(base,want)=="matched_synthetic_only"
for key,value,expected in (("revision",1,"held_scope"),("revision",True,"held_scope"),("consent","silence","held_scope"),("scope_change","external","held_scope"),("receipt_role","decision-A","held_privacy"),("review_role","decision-A","held_privacy"),("visibility",["protected-intake","decision-A"],"held_privacy"),("service_preserved",False,"held_restriction"),("review_hours",72,"held_restriction"),("actual_notice_sent",True,"held_scope")):
    c=dict(base);c[key]=value;assert check(c,digest(c))==expected
assert check(base,"wrong")=="held_scope"
print("NONCOERCION R04: withdrawal receipt and no scope expansion; eleven held, fictional.")
