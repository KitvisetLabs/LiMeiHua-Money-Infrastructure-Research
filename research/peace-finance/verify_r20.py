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
h=json.loads((here/"r19_review_history.json").read_text(encoding="utf-8"))
raw=(here/"r18_review_reference.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==h["parent_fixture_blob"]
assert h["actual_people"]==0 and h["actual_finance"] is h["actual_notice_sent"] is h["actual_approval"] is h["actual_release"] is h["empirical_peace_effect"] is None
def revision(c,seq,prior):
    return {"role":q["review_role"],"sequence":seq,"prior":prior,"review_digest":pin(enc(reference(c))),"source":h["parent_fixture_blob"],"approval":None}
first=revision(a,1,None);one=pin(enc(first));second=revision(b,2,one)
def compare(history):
    return "desk_history_only" if history==[enc(first),enc(second)] else "held"
j=json.loads((here/"r20_history_checkpoint.json").read_text(encoding="utf-8"))
raw=(here/"r19_review_history.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==j["parent_fixture_blob"]
assert j["actual_people"]==0 and j["actual_finance"] is j["actual_notice_sent"] is j["actual_approval"] is j["actual_release"] is j["empirical_peace_effect"] is None
def checkpoint(history):
    return {"scope":"fictional-history-checkpoint","length":len(history),"ordered_digest":pin(enc([pin(x) for x in history])),"source":j["parent_fixture_blob"],"approval":None}
full=[enc(first),enc(second)];expected=enc(checkpoint(full))
def check(history,raw,digest):
    return "desk_checkpoint_only" if compare(history)=="desk_history_only" and raw==expected and digest==pin(expected) else "held"
assert check(full,expected,pin(expected))=="desk_checkpoint_only"
for history in (full[:1],full[1:],full[::-1],[full[0],full[0]],[]):
    r=enc(checkpoint(history));assert check(history,r,pin(r))=="held"
for key,value in (("source","wrong"),("approval",True),("length",1),("ordered_digest","wrong")):
    d=checkpoint(full);d[key]=value;r=enc(d);assert check(full,r,pin(r))=="held"
print("PEACE R20: one checkpoint match, nine held, no actual audit approval.")
