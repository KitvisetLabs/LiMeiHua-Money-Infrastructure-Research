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
o=json.loads((here/"r21_expected_prefix.json").read_text(encoding="utf-8"))
raw=(here/"r20_history_checkpoint.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==o["parent_fixture_blob"]
assert o["actual_people"]==0 and o["actual_finance"] is o["actual_notice_sent"] is o["actual_approval"] is o["actual_release"] is o["empirical_peace_effect"] is None
def prefix_record(history):
    return {"scope":"fictional-expected-prefix","length":len(history),"prefix_digest":pin(enc([pin(x) for x in history])),"source":o["parent_fixture_blob"],"approval":None}
ref=enc(prefix_record(full[:1]));rp=pin(ref)
def check_prefix(history,raw,digest):
    return "desk_prefix_only" if compare(history)=="desk_history_only" and raw==ref and digest==rp else "held"
u=json.loads((here/"r22_prefix_revision.json").read_text(encoding="utf-8"))
raw=(here/"r21_expected_prefix.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==u["parent_fixture_blob"]
assert u["actual_people"]==0 and u["actual_finance"] is u["actual_notice_sent"] is u["actual_approval"] is u["actual_release"] is u["empirical_peace_effect"] is None
z=json.loads((here/"r23_revision_label.json").read_text(encoding="utf-8"))
raw=(here/"r22_prefix_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==z["parent_fixture_blob"]
assert z["actual_people"]==0 and z["actual_finance"] is z["actual_notice_sent"] is z["actual_approval"] is z["actual_release"] is z["empirical_peace_effect"] is None
def label(n,expected):
    return {"scope":"fictional-expected-revision-label","revision":n,"expected_prefix":expected,"source":z["parent_fixture_blob"],"approval":None}
canonical=enc(label(1,rp));lp=pin(canonical)
def check_label(raw,digest,prefix,prefix_pin):
    return "desk_label_only" if raw==canonical and digest==lp and check_prefix(full,prefix,prefix_pin)=="desk_prefix_only" else "held"
j=json.loads((here/"r24_label_conflict.json").read_text(encoding="utf-8"))
raw=(here/"r23_revision_label.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==j["parent_fixture_blob"]
assert j["actual_people"]==0 and j["actual_finance"] is j["actual_notice_sent"] is j["actual_approval"] is j["actual_release"] is j["empirical_peace_effect"] is None
def check_set(items):
    if len(items)!=1:return "held_ambiguous"
    raw,digest=items[0]
    return check_label(raw,digest,ref,rp)
v25=json.loads((here/"r25_label_set_scope.json").read_text(encoding="utf-8"))
raw=(here/"r24_label_conflict.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v25["parent_fixture_blob"]
assert v25["actual_people"]==0 and v25["actual_finance"] is v25["actual_notice_sent"] is v25["actual_approval"] is v25["actual_release"] is v25["empirical_peace_effect"] is None
def set_ref(items,role):
    return {"scope":"fictional-label-set","role":role,"count":len(items),"ordered_digests":[digest for _,digest in items],"source":v25["parent_fixture_blob"],"approval":None}
items=[(canonical,lp)];expected=enc(set_ref(items,"fictional-independent-desk"))
def verify_set(items,raw,digest):
    return "desk_set_scope_only" if raw==expected and pin(expected)==digest and check_set(items)=="desk_label_only" else "held"
v26=json.loads((here/"r26_label_category_scope.json").read_text(encoding="utf-8"))
raw=(here/"r25_label_set_scope.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v26["parent_fixture_blob"]
assert v26["actual_people"]==0 and v26["actual_finance"] is v26["actual_notice_sent"] is v26["actual_approval"] is v26["actual_release"] is v26["empirical_peace_effect"] is None
def declared_scope(items):
    return {"scope":"fictional-candidate-set-scope","role":"fictional-independent-desk","count":len(items),"set_digest":pin(enc(set_ref(items,"fictional-independent-desk"))),"source":v26["parent_fixture_blob"],"approval":None}
sc=enc(declared_scope(items));scp=pin(sc)
def verify_declared(items,raw,digest):
    return "desk_declared_scope_only" if raw==sc and digest==scp and verify_set(items,expected,pin(expected))=="desk_set_scope_only" else "held"
assert verify_declared(items,sc,scp)=="desk_declared_scope_only"
for k,val in (("count",True),("count",2),("role","requester"),("set_digest","wrong"),("source","wrong"),("approval",True)):
    bad=declared_scope(items);bad[k]=val;rb=enc(bad);assert verify_declared(items,rb,pin(rb))=="held"
d=v26["desk"]
def analyze(alloc):
    assert len(alloc)==3 and sum(alloc)+d["reserve"]==100 and all(type(x) is int and x>=0 for x in alloc)
    unmet=[max(0,n-a) for a,n in zip(alloc,d["needs"])]
    leakage=[max(0,a-c) for a,c in zip(alloc,d["category_ceiling"])]
    return unmet,leakage,"held_pending_local_review" if not any(leakage) else "held_category_leakage"
assert analyze(d["baseline"])==([0,10,20],[0,0,0],"held_pending_local_review")
assert analyze(d["leakage"])==([10,10,10],[0,0,10],"held_category_leakage")
assert d["local_review"] is False
print("PEACE R26: six scope holds; equal hypothetical unmet totals30 but leakage redistributes harm; no release.")
