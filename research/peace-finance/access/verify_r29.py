from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r29_expected_revision_digest.json").read_text(encoding="utf-8"))
r=(h/"r28_role_digest.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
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
def reference(role,revision,digest):
    return {"scope":"fictional-expected-role-revision","role":role,"revision":revision,"digest":digest,"source":p["parent_fixture_blob"]}
ra=reference(a["role"],2,expected_a);rb=reference(b["role"],3,expected_b)
rpa,rpb=pin(ra),pin(rb)
def scoped(a,b,ra,rb,pa,pb):
    if not ra or not rb:return "held_missing"
    if ra!=reference("fictional-evidence-a",2,expected_a) or rb!=reference("fictional-evidence-b",3,expected_b) or pin(ra)!=pa or pin(rb)!=pb or pa!=rpa or pb!=rpb:return "held_reference"
    if type(ra["revision"]) is not int or type(rb["revision"]) is not int:return "held_reference"
    return checked(a,b,ra["digest"],rb["digest"])
assert scoped(a,b,ra,rb,rpa,rpb)==(F(4,10),F(6,10))
for key,val in (("role","requester"),("revision",2),("digest",expected_a),("source","wrong")):
    bad=dict(rb);bad[key]=val
    assert scoped(a,b,ra,bad,rpa,pin(bad))=="held_reference"
assert scoped(a,b,ra,None,rpa,rpb)=="held_missing"
assert scoped(a,b,rb,ra,rpb,rpa)=="held_reference"
print("ACCESS R29: separate expected revision digests, six altered/missing reference controls.")
