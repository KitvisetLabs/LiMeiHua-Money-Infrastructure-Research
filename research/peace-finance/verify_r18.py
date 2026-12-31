from pathlib import Path
import json,hashlib
here=Path(__file__).parent
q=json.loads((here/"r18_review_reference.json").read_text(encoding="utf-8"))
raw=(here/"r17_notice_provenance.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==q["parent_fixture_blob"]
p=json.loads(raw)
assert q["actual_people"]==0 and q["actual_finance"] is q["actual_notice_sent"] is q["actual_approval"] is q["actual_release"] is q["empirical_peace_effect"] is None
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_notice_sent"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
def read(path,pin):
    raw=path.read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==pin
    return json.loads(raw)
s=read(here/"r16_notice_scope.json",p["parent_fixture_blob"])
r=read(here/"r15_partial_vector.json",p["vector_fixture_blob"])
by_id={c["id"]:c for c in r["cases"]}
def enc(v):return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def pin(v):return hashlib.sha256(v).hexdigest()
def notice(c):
    return dict(s["scope"],case=c["id"],vector_digest=pin(enc(c["observed"])),changes=c["change_notice"],status=c["expected"],scope_blob=p["parent_fixture_blob"],vector_blob=p["vector_fixture_blob"])
def check(c,raw,digest):
    want=enc(notice(c));return "desk_match_only" if raw==want and digest==pin(want) else "held"
a,b=[by_id[p[k]] for k in ("expected_case","changed_case")]
def reference(c):
    return {"role":q["review_role"],"notice_digest":pin(enc(notice(c))),"source_blob":q["parent_fixture_blob"],"status":"desk_reference_only","approval":None}
def check_review(c,raw,digest):
    expected=enc(reference(c));return "desk_reference_only" if raw==expected and digest==pin(expected) else "held"
for c in (a,b):
    r=reference(c);raw=enc(r)
    assert check_review(c,raw,pin(raw))=="desk_reference_only"
    for k,value in (("role","requester"),("source_blob","stale"),("notice_digest","different"),("approval",True),("status","approved")):
        bad=dict(r);bad[k]=value;rb=enc(bad);assert check_review(c,rb,pin(rb))=="held"
    assert check_review(c,b"",pin(b""))=="held"
raw=enc(reference(a));assert check_review(b,raw,pin(raw))=="held"
print("PEACE R18: two local review references, 13 held controls; no reviewer/approval/send.")
