from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r28_role_digest.json").read_text(encoding="utf-8"))
r=(h/"r27_stale_roles.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def entry(role,values,revision):
    return {"role":role,"values":values,"revision":revision,"source":p["parent_fixture_blob"],"scope":"toy-target-10/common-exclusion-count"}
a=entry("fictional-evidence-a",[0,1],2);b=entry("fictional-evidence-b",[1,2],3)
def correlate(a,b):
    if not a or not b:return "held_missing"
    if [a["role"],b["role"]]!=["fictional-evidence-a","fictional-evidence-b"] or any(v["source"]!=p["parent_fixture_blob"] or v["scope"]!="toy-target-10/common-exclusion-count" for v in (a,b)):return "held_scope"
    if any(type(v["revision"]) is not int for v in (a,b)) or [a["revision"],b["revision"]]!=[2,3]:return "held_stale"
    if any(not v["values"] or any(type(c) is not int or not 0<=c<=2 for c in v["values"]) for v in (a,b)):return "held_invalid"
    cs=set(a["values"])&set(b["values"])
    if not cs:return "held_conflict"
    return F(min(3+c for c in cs),10),F(max(min(6,5+c) for c in cs),10)
def enc(record):return json.dumps(record,sort_keys=True,separators=(",",":")).encode()
def pin(record):return hashlib.sha256(enc(record)).hexdigest()
expected_a,expected_b=pin(a),pin(b)
def checked(a,b,pa,pb):
    if not a or not b:return "held_missing"
    if pin(a)!=pa or pin(b)!=pb or pa!=expected_a or pb!=expected_b:return "held_digest"
    return correlate(a,b)
assert checked(a,b,expected_a,expected_b)==(F(4,10),F(6,10))
for key,val in (("revision",2),("values",[2]),("source","wrong"),("role","fictional-evidence-a")):
    bad=dict(b);bad[key]=val
    assert checked(a,bad,expected_a,expected_b)=="held_digest"
    assert checked(a,bad,expected_a,pin(bad))=="held_digest"
assert checked(a,None,expected_a,expected_b)=="held_missing"
print("ACCESS R28: exact separate role revision digests; nine adverse controls held.")
