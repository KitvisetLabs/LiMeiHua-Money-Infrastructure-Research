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
v27=json.loads((here/"r27_scope_needs_sensitivity.json").read_text(encoding="utf-8"))
raw=(here/"r26_label_category_scope.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v27["parent_fixture_blob"]
assert v27["actual_people"]==0 and v27["actual_finance"] is v27["actual_notice_sent"] is v27["actual_approval"] is v27["actual_release"] is v27["empirical_peace_effect"] is None
def declaration(role,scope_digest):
    return {"role":role,"scope":"fictional-independent-set-scope-declaration","declared_scope_digest":scope_digest,"source":v27["parent_fixture_blob"],"approval":None}
want=enc(declaration("fictional-independent-desk",scp));wp=pin(want)
def check_declaration(raw,digest,prior,prior_pin):
    return "desk_declaration_only" if raw==want and digest==wp and verify_declared(items,prior,prior_pin)=="desk_declared_scope_only" else "held"
v28=json.loads((here/"r28_reserve_review.json").read_text(encoding="utf-8"))
raw=(here/"r27_scope_needs_sensitivity.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v28["parent_fixture_blob"]
assert v28["actual_people"]==0 and v28["actual_finance"] is v28["actual_notice_sent"] is v28["actual_approval"] is v28["actual_release"] is v28["empirical_peace_effect"] is None
def review_scope(reviewer,request,category):
    return {"scope":"fictional-reserve-review-desk","role":reviewer,"request":request,"category":category,"decl_digest":wp,"source":v28["parent_fixture_blob"],"approval":None}
good=enc(review_scope("fictional-independent-desk","request-01","civilian-continuity"));gp=pin(good)
def check_review(raw,digest):
    return "desk_scope_only" if raw==good and digest==gp and check_declaration(want,wp,sc,scp)=="desk_declaration_only" else "held"
v29=json.loads((here/"r29_reserve_uncertainty.json").read_text(encoding="utf-8"))
raw=(here/"r28_reserve_review.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v29["parent_fixture_blob"]
assert v29["actual_people"]==0 and v29["actual_finance"] is v29["actual_notice_sent"] is v29["actual_approval"] is v29["actual_release"] is v29["empirical_peace_effect"] is None
def scope(bounds,needs):
    return {"scope":"fictional-reserve-uncertainty","review_digest":gp,"source":v29["parent_fixture_blob"],"reserve_bounds":bounds,"needs_bounds":needs,"approval":None}
want29=enc(scope(v29["reserve_bounds"],v29["needs_bounds"]));pin29=pin(want29)
def check_scope(raw,digest):
    return "desk_bounds_only" if raw==want29 and digest==pin29 and check_review(good,gp)=="desk_scope_only" else "held"
v30=json.loads((here/"r30_ceiling_evidence.json").read_text(encoding="utf-8"))
raw=(here/"r29_reserve_uncertainty.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v30["parent_fixture_blob"]
assert v30["actual_people"]==0 and v30["actual_finance"] is v30["actual_notice_sent"] is v30["actual_approval"] is v30["actual_release"] is v30["empirical_peace_effect"] is None
def evidence(bounds,role,source):
    return {"scope":"fictional-reserve-evidence","bounds":bounds,"role":role,"source":source,"approval":None}
claim=evidence([6,8],"fictional-independent-desk",v30["parent_fixture_blob"])
expected30=enc(claim);ep=pin(expected30)
def check_evidence(raw,digest):
    return "desk_evidence_only" if raw==expected30 and digest==ep and check_scope(want29,pin29)=="desk_bounds_only" else "held"
v31=json.loads((here/"r31_reconciled_evidence.json").read_text(encoding="utf-8"))
raw=(here/"r30_ceiling_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v31["parent_fixture_blob"]
assert v31["actual_people"]==0 and v31["actual_finance"] is v31["actual_notice_sent"] is v31["actual_approval"] is v31["actual_release"] is v31["empirical_peace_effect"] is None
def secondary_observation(bounds,role):
    return {"scope":"fictional-secondary-reserve-observation","bounds":bounds,"role":role,"primary_digest":ep,"source":v31["parent_fixture_blob"],"approval":None}
def reconcile(bounds,role):
    if role!="fictional-second-desk" or check_evidence(expected30,ep)!="desk_evidence_only":return "held_scope"
    lo=max(v31["desk_bounds"][0],bounds[0]);hi=min(v31["desk_bounds"][1],bounds[1])
    return (lo,hi,"held_local_review") if lo<=hi else "held_conflict"
assert [reconcile(b,"fictional-second-desk") for b in v31["second_bounds"]]==[(7,8,"held_local_review"),"held_conflict",(6,8,"held_local_review")]
assert reconcile([7,9],"fictional-independent-desk")=="held_scope"
secondary=enc(secondary_observation([7,9],"fictional-second-desk"));sr=pin(secondary)
def review(raw,digest):
    return "held_local_review" if raw==secondary and digest==sr else "held_scope"
v32=json.loads((here/"r32_local_review_request.json").read_text(encoding="utf-8"))
raw=(here/"r31_reconciled_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v32["parent_fixture_blob"]
assert v32["actual_people"]==0 and v32["actual_finance"] is v32["actual_notice_sent"] is v32["actual_approval"] is v32["actual_release"] is v32["empirical_peace_effect"] is None
def local_request(category,amount,bounds):
    return {"scope":"fictional-local-review-request","role":"fictional-local-reviewer","category":category,"amount":amount,"bounds":bounds,"reserve_evidence":sr,"source":v32["parent_fixture_blob"],"approval":None}
expected32=enc(local_request(v32["review_category"],7,v32["reserve_bounds"]));e32=pin(expected32)
def validate_local_request(raw,digest):
    return "held_local_review" if raw==expected32 and digest==e32 and review(secondary,sr)=="held_local_review" else "held_scope"
v33=json.loads((here/"r33_review_version.json").read_text(encoding="utf-8"))
raw=(here/"r32_local_review_request.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v33["parent_fixture_blob"]
assert v33["actual_people"]==0 and v33["actual_finance"] is v33["actual_notice_sent"] is v33["actual_approval"] is v33["actual_release"] is v33["empirical_peace_effect"] is None
def versioned(category,version):
    return {"scope":"fictional-versioned-local-review","category":category,"version":version,"request_digest":e32,"source":v33["parent_fixture_blob"],"approval":None}
want33=enc(versioned(v33["category"],v33["review_version"]));p33=pin(want33)
def check_version(raw,digest):
    return "held_local_review" if raw==want33 and digest==p33 and validate_local_request(expected32,e32)=="held_local_review" else "held_scope"
v34=json.loads((here/"r34_revision_conflict.json").read_text(encoding="utf-8"))
raw=(here/"r33_review_version.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v34["parent_fixture_blob"]
assert v34["actual_people"]==0 and v34["actual_finance"] is v34["actual_notice_sent"] is v34["actual_approval"] is v34["actual_release"] is v34["empirical_peace_effect"] is None
def revision_set(records):
    if len(records)!=1:return "held_conflict"
    raw,digest=records[0]
    return check_version(raw,digest)
v35=json.loads((here/"r35_conflict_resolution.json").read_text(encoding="utf-8"))
raw=(here/"r34_revision_conflict.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v35["parent_fixture_blob"]
assert v35["actual_people"]==0 and v35["actual_finance"] is v35["actual_notice_sent"] is v35["actual_approval"] is v35["actual_release"] is v35["empirical_peace_effect"] is None
alternate=versioned(v33["category"],2);ar=enc(alternate);ap=pin(ar)
records=[(want33,p33),(ar,ap)]
assert revision_set(records)=="held_conflict"
def conflict_record(role,candidate_digests):
    return {"scope":"fictional-conflict-review","role":role,"candidates":candidate_digests,"source":v35["parent_fixture_blob"],"status":"unresolved","approval":None}
cr=enc(conflict_record("fictional-independent-conflict-desk",[p33,ap]));cp=pin(cr)
def check_conflict(raw,digest,candidates):
    return "held_unresolved_review" if raw==cr and digest==cp and candidates==records and revision_set(candidates)=="held_conflict" else "held_scope"
v36=json.loads((here/"r36_conflict_evidence.json").read_text(encoding="utf-8"))
raw=(here/"r35_conflict_resolution.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v36["parent_fixture_blob"]
assert v36["actual_people"]==0 and v36["actual_finance"] is v36["actual_notice_sent"] is v36["actual_approval"] is v36["actual_release"] is v36["empirical_peace_effect"] is None
def conflict_evidence(candidates,digest):
    return {"scope":"fictional-conflict-review-evidence","role":"fictional-independent-review-evidence","candidate_digests":[x[1] for x in candidates],"review_digest":digest,"source":v36["parent_fixture_blob"],"approval":None}
want36=enc(conflict_evidence(records,cp));p36=pin(want36)
def verify_evidence(candidates,review_raw,review_pin,raw,digest):
    return "held_unresolved_review" if raw==want36 and digest==p36 and check_conflict(review_raw,review_pin,candidates)=="held_unresolved_review" else "held_scope"
v37=json.loads((here/"r37_conflict_freshness.json").read_text(encoding="utf-8"))
raw=(here/"r36_conflict_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v37["parent_fixture_blob"]
assert v37["actual_people"]==0 and v37["actual_finance"] is v37["actual_notice_sent"] is v37["actual_approval"] is v37["actual_release"] is v37["empirical_peace_effect"] is None
def freshness(role,revision):
    return {"scope":"fictional-conflict-review-evidence-freshness","role":role,"revision":revision,"evidence_digest":p36,"source":v37["parent_fixture_blob"],"approval":None}
want37=enc(freshness("fictional-independent-freshness-desk",v37["expected_revision"]));p37=pin(want37)
def verify_fresh(raw,digest):
    return "held_unresolved_review" if raw==want37 and digest==p37 and verify_evidence(records,cr,cp,want36,p36)=="held_unresolved_review" else "held_scope"
v38=json.loads((here/"r38_freshness_declaration.json").read_text(encoding="utf-8"))
raw=(here/"r37_conflict_freshness.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v38["parent_fixture_blob"]
assert v38["actual_people"]==0 and v38["actual_finance"] is v38["actual_notice_sent"] is v38["actual_approval"] is v38["actual_release"] is v38["empirical_peace_effect"] is None
def freshness_decl(role,digest):
    return {"scope":"fictional-conflict-freshness-declaration","role":role,"freshness_digest":digest,"expected_revision":2,"source":v38["parent_fixture_blob"],"approval":None}
want38=enc(freshness_decl("fictional-independent-freshness-declaration-desk",p37));p38=pin(want38)
def check_freshness_decl(raw,digest,prior,prior_pin):
    return "held_unresolved_review" if raw==want38 and digest==p38 and verify_fresh(prior,prior_pin)=="held_unresolved_review" else "held_scope"
v39=json.loads((here/"r39_current_conflict_decl.json").read_text(encoding="utf-8"))
raw=(here/"r38_freshness_declaration.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v39["parent_fixture_blob"]
assert v39["actual_people"]==0 and v39["actual_finance"] is v39["actual_notice_sent"] is v39["actual_approval"] is v39["actual_release"] is v39["empirical_peace_effect"] is None
def current_conflict(role,revision,digest):
    return {"scope":"fictional-current-conflict-declaration","role":role,"revision":revision,"freshness_declaration_digest":digest,"source":v39["parent_fixture_blob"],"approval":None}
want39=enc(current_conflict("fictional-independent-current-desk",2,p38));p39=pin(want39)
def check_current_conflict(raw,digest,prior,prior_pin):
    return "held_unresolved_review" if raw==want39 and digest==p39 and check_freshness_decl(prior,prior_pin,want37,p37)=="held_unresolved_review" else "held_scope"
v40=json.loads((here/"r40_request_receipt.json").read_text(encoding="utf-8"))
raw=(here/"r39_current_conflict_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v40["parent_fixture_blob"]
assert v40["actual_people"]==0 and v40["actual_finance"] is v40["actual_notice_sent"] is v40["actual_approval"] is v40["actual_release"] is v40["empirical_peace_effect"] is None
def request_receipt(role,request_digest,conflict_digest):
    return {"scope":"fictional-request-receipt","role":role,"request_digest":request_digest,"conflict_digest":conflict_digest,"source":v40["parent_fixture_blob"],"status":"unresolved","approval":None}
rec40=enc(request_receipt("fictional-conflict-receipt-desk",e32,p39));rp40=pin(rec40)
def check_request_receipt(raw,digest):
    return "held_unresolved_review" if raw==rec40 and digest==rp40 and check_current_conflict(want39,p39,want38,p38)=="held_unresolved_review" else "held_scope"
v41=json.loads((here/"r41_receipt_revision.json").read_text(encoding="utf-8"))
raw=(here/"r40_request_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v41["parent_fixture_blob"]
assert v41["actual_people"]==0 and v41["actual_finance"] is v41["actual_notice_sent"] is v41["actual_approval"] is v41["actual_release"] is v41["empirical_peace_effect"] is None
def receipt_revision(role,revision,digest):
    return {"scope":"fictional-current-request-receipt-revision","role":role,"revision":revision,"receipt_digest":digest,"source":v41["parent_fixture_blob"],"approval":None}
rv41=enc(receipt_revision("fictional-receipt-revision-desk",1,rp40));rpin41=pin(rv41)
def check_receipt_revision(raw,digest):
    return "held_unresolved_review" if raw==rv41 and digest==rpin41 and check_request_receipt(rec40,rp40)=="held_unresolved_review" else "held_scope"
v42=json.loads((here/"r42_receipt_evidence.json").read_text(encoding="utf-8"))
raw=(here/"r41_receipt_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v42["parent_fixture_blob"]
assert v42["actual_people"]==0 and v42["actual_finance"] is v42["actual_notice_sent"] is v42["actual_approval"] is v42["actual_release"] is v42["empirical_peace_effect"] is None
def receipt_evidence(role,revision_digest,receipt_digest):
    return {"scope":"fictional-receipt-revision-evidence","role":role,"revision_digest":revision_digest,"receipt_digest":receipt_digest,"source":v42["parent_fixture_blob"],"approval":None}
want42=enc(receipt_evidence("fictional-independent-receipt-evidence-desk",rpin41,rp40));p42=pin(want42)
def check_receipt_evidence(raw,digest):
    return "held_unresolved_review" if raw==want42 and digest==p42 and check_receipt_revision(rv41,rpin41)=="held_unresolved_review" else "held_scope"
v43=json.loads((here/"r43_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw=(here/"r42_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v43["parent_fixture_blob"]
assert v43["actual_people"]==0 and v43["actual_finance"] is v43["actual_notice_sent"] is v43["actual_approval"] is v43["actual_release"] is v43["empirical_peace_effect"] is None
def receipt_evidence_decl(role,evidence_digest):
    return {"scope":"fictional-receipt-evidence-declaration","role":role,"evidence_digest":evidence_digest,"source":v43["parent_fixture_blob"],"approval":None}
want43=enc(receipt_evidence_decl("fictional-independent-receipt-declaration-desk",p42));p43=pin(want43)
def check_receipt_evidence_decl(raw,digest,prior,prior_pin):
    return "held_unresolved_review" if raw==want43 and digest==p43 and check_receipt_evidence(prior,prior_pin)=="held_unresolved_review" else "held_scope"
v44=json.loads((here/"r44_evidence_revision.json").read_text(encoding="utf-8"))
raw=(here/"r43_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==v44["parent_fixture_blob"]
assert v44["actual_people"]==0 and v44["actual_finance"] is v44["actual_notice_sent"] is v44["actual_approval"] is v44["actual_release"] is v44["empirical_peace_effect"] is None
def independent_evidence_revision(role,revision,digest):
    return {"scope":"fictional-independent-evidence-revision","role":role,"revision":revision,"declaration_digest":digest,"source":v44["parent_fixture_blob"],"approval":None}
want44=enc(independent_evidence_revision("fictional-independent-evidence-revision-desk",2,p43));p44=pin(want44)
def check_evidence_revision(raw,digest):
    return "held_unresolved_review" if raw==want44 and digest==p44 and check_receipt_evidence_decl(want43,p43,want42,p42)=="held_unresolved_review" else "held_scope"
assert check_evidence_revision(want44,p44)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad=independent_evidence_revision("fictional-independent-evidence-revision-desk",2,p43);bad[k]=val;r=enc(bad);assert check_evidence_revision(r,pin(r))=="held_scope"
print("PEACE R44: independent fictional evidence revision2, seven controls held; unresolved remains.")

v45=json.loads((here/"r45_evidence_revision_receipt.json").read_text(encoding="utf-8"))
raw45=(here/"r44_evidence_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw45)).encode()+b"\0"+raw45).hexdigest()==v45["parent_fixture_blob"]
assert v45["actual_people"]==0 and v45["actual_finance"] is v45["actual_notice_sent"] is v45["actual_approval"] is v45["actual_release"] is v45["empirical_peace_effect"] is None
def receipt45(role,revision_digest,declaration_digest):
    return {"scope":"fictional-independent-revision-receipt","role":role,"revision_digest":revision_digest,"declaration_digest":declaration_digest,"source":v45["parent_fixture_blob"],"approval":None}
want45=enc(receipt45("fictional-independent-revision-receipt-desk",p44,p43));p45=pin(want45)
def check45(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want45 and digest==p45 and check_evidence_revision(prior,prior_digest)=="held_unresolved_review" else "held_scope"
assert check45(want45,p45,want44,p44)=="held_unresolved_review"
for k,val in (("role","fictional-independent-evidence-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad45=receipt45("fictional-independent-revision-receipt-desk",p44,p43);bad45[k]=val;r45=enc(bad45);assert check45(r45,pin(r45),want44,p44)=="held_scope"
assert check45(want45,p45,want43,p43)=="held_scope"
print("PEACE R45: separate revision receipt, six controls held, unresolved remains.")

v46=json.loads((here/"r46_revision_receipt_decl.json").read_text(encoding="utf-8"))
raw46=(here/"r45_evidence_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw46)).encode()+b"\0"+raw46).hexdigest()==v46["parent_fixture_blob"]
assert v46["actual_people"]==0 and v46["actual_finance"] is v46["actual_notice_sent"] is v46["actual_approval"] is v46["actual_release"] is v46["empirical_peace_effect"] is None
def declaration46(role,receipt_pin,revision_pin):
    return {"scope":"fictional-current-revision-receipt-declaration","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v46["parent_fixture_blob"],"approval":None}
want46=enc(declaration46("fictional-independent-current-declaration-desk",p45,p44));p46=pin(want46)
def check46(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if type(raw) is bytes and len(raw)<=1024 and raw==want46 and digest==p46 and check45(prior,prior_digest,want44,p44)=="held_unresolved_review" else "held_scope"
assert check46(want46,p46,want45,p45)=="held_unresolved_review"
for k,val in (("role","fictional-independent-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad46=declaration46("fictional-independent-current-declaration-desk",p45,p44);bad46[k]=val;r46=enc(bad46);assert check46(r46,pin(r46),want45,p45)=="held_scope"
assert check46(want46,p46,want44,p44)=="held_scope"
assert check46(b"x"*1025,p46,want45,p45)=="held_scope"
print("PEACE R46: bounded current declaration, seven holds; review unresolved.")

v47=json.loads((here/"r47_decl_revision.json").read_text(encoding="utf-8"))
raw47=(here/"r46_revision_receipt_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw47)).encode()+b"\0"+raw47).hexdigest()==v47["parent_fixture_blob"]
assert v47["actual_people"]==0 and v47["actual_finance"] is v47["actual_notice_sent"] is v47["actual_approval"] is v47["actual_release"] is v47["empirical_peace_effect"] is None
def revision47(role,revision,declaration_pin):
    return {"scope":"fictional-current-receipt-declaration-revision","role":role,"revision":revision,"declaration_digest":declaration_pin,"source":v47["parent_fixture_blob"],"approval":None}
want47=enc(revision47("fictional-independent-declaration-revision-desk",2,p46));p47=pin(want47)
def check47(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want47 and digest==p47 and check46(prior,prior_digest,want45,p45)=="held_unresolved_review" else "held_scope"
assert check47(want47,p47,want46,p46)=="held_unresolved_review"
for k,val in (("role","fictional-independent-current-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad47=revision47("fictional-independent-declaration-revision-desk",2,p46);bad47[k]=val;r47=enc(bad47);assert check47(r47,pin(r47),want46,p46)=="held_scope"
assert check47(want47,p47,want45,p45)=="held_scope"
print("PEACE R47: independent declaration revision2, eight scope holds; unresolved.")

v48=json.loads((here/"r48_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw48=(here/"r47_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw48)).encode()+b"\0"+raw48).hexdigest()==v48["parent_fixture_blob"]
assert v48["actual_people"]==0 and v48["actual_finance"] is v48["actual_notice_sent"] is v48["actual_approval"] is v48["actual_release"] is v48["empirical_peace_effect"] is None
def receipt48(role,revision_pin,declaration_pin):
    return {"scope":"fictional-declaration-revision-evidence-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":declaration_pin,"source":v48["parent_fixture_blob"],"approval":None}
want48=enc(receipt48("fictional-independent-revision-evidence-receipt-desk",p47,p46));p48=pin(want48)
def check48(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want48 and digest==p48 and check47(prior,prior_digest,want46,p46)=="held_unresolved_review" else "held_scope"
assert check48(want48,p48,want47,p47)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad48=receipt48("fictional-independent-revision-evidence-receipt-desk",p47,p46);bad48[k]=val;r48=enc(bad48);assert check48(r48,pin(r48),want47,p47)=="held_scope"
assert check48(want48,p48,want46,p46)=="held_scope"
print("PEACE R48: independent revision evidence receipt, six holds, unresolved.")

v49=json.loads((here/"r49_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw49=(here/"r48_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw49)).encode()+b"\0"+raw49).hexdigest()==v49["parent_fixture_blob"]
assert v49["actual_people"]==0 and v49["actual_finance"] is v49["actual_notice_sent"] is v49["actual_approval"] is v49["actual_release"] is v49["empirical_peace_effect"] is None
def declaration49(role,receipt_pin,revision_pin):
    return {"scope":"fictional-declaration-revision-receipt-evidence-declaration","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v49["parent_fixture_blob"],"approval":None}
want49=enc(declaration49("fictional-independent-receipt-evidence-declaration-desk",p48,p47));p49=pin(want49)
def check49(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want49 and digest==p49 and check48(prior,prior_digest,want47,p47)=="held_unresolved_review" else "held_scope"
assert check49(want49,p49,want48,p48)=="held_unresolved_review"
for k,val in (("role","fictional-independent-revision-evidence-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad49=declaration49("fictional-independent-receipt-evidence-declaration-desk",p48,p47);bad49[k]=val;r49=enc(bad49);assert check49(r49,pin(r49),want48,p48)=="held_scope"
assert check49(want49,p49,want47,p47)=="held_scope"
print("PEACE R49: independent receipt evidence declaration, six holds, unresolved.")

v50=json.loads((here/"r50_receipt_decl_revision.json").read_text(encoding="utf-8"))
raw50=(here/"r49_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw50)).encode()+b"\0"+raw50).hexdigest()==v50["parent_fixture_blob"]
assert v50["actual_people"]==0 and v50["actual_finance"] is v50["actual_notice_sent"] is v50["actual_approval"] is v50["actual_release"] is v50["empirical_peace_effect"] is None
def revision50(role,revision,decl_pin):
    return {"scope":"fictional-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v50["parent_fixture_blob"],"approval":None}
want50=enc(revision50("fictional-independent-receipt-declaration-revision-desk",2,p49));p50=pin(want50)
def check50(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want50 and digest==p50 and check49(prior,prior_digest,want48,p48)=="held_unresolved_review" else "held_scope"
assert check50(want50,p50,want49,p49)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad50=revision50("fictional-independent-receipt-declaration-revision-desk",2,p49);bad50[k]=val;r50=enc(bad50);assert check50(r50,pin(r50),want49,p49)=="held_scope"
assert check50(want50,p50,want48,p48)=="held_scope"
print("PEACE R50: receipt evidence declaration revision2; eight holds, unresolved.")

v51=json.loads((here/"r51_decl_revision_evidence.json").read_text(encoding="utf-8"))
raw51=(here/"r50_receipt_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw51)).encode()+b"\0"+raw51).hexdigest()==v51["parent_fixture_blob"]
assert v51["actual_people"]==0 and v51["actual_finance"] is v51["actual_notice_sent"] is v51["actual_approval"] is v51["actual_release"] is v51["empirical_peace_effect"] is None
def evidence51(role,revision_pin,decl_pin):
    return {"scope":"fictional-receipt-declaration-revision-evidence","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v51["parent_fixture_blob"],"approval":None}
want51=enc(evidence51("fictional-independent-receipt-declaration-revision-evidence-desk",p50,p49));p51=pin(want51)
def check51(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want51 and digest==p51 and check50(prior,prior_digest,want49,p49)=="held_unresolved_review" else "held_scope"
assert check51(want51,p51,want50,p50)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad51=evidence51("fictional-independent-receipt-declaration-revision-evidence-desk",p50,p49);bad51[k]=val;r51=enc(bad51);assert check51(r51,pin(r51),want50,p50)=="held_scope"
assert check51(want51,p51,want49,p49)=="held_scope"
print("PEACE R51: independent declaration revision evidence, six controls held, unresolved.")

v52=json.loads((here/"r52_revision_evidence_decl.json").read_text(encoding="utf-8"))
raw52=(here/"r51_decl_revision_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw52)).encode()+b"\0"+raw52).hexdigest()==v52["parent_fixture_blob"]
assert v52["actual_people"]==0 and v52["actual_finance"] is v52["actual_notice_sent"] is v52["actual_approval"] is v52["actual_release"] is v52["empirical_peace_effect"] is None
def declaration52(role,evidence_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-evidence-declaration","role":role,"evidence_digest":evidence_pin,"revision_digest":revision_pin,"source":v52["parent_fixture_blob"],"approval":None}
want52=enc(declaration52("fictional-independent-revision-evidence-declaration-desk",p51,p50));p52=pin(want52)
def check52(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want52 and digest==p52 and check51(prior,prior_digest,want50,p50)=="held_unresolved_review" else "held_scope"
assert check52(want52,p52,want51,p51)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-declaration-revision-evidence-desk"),("evidence_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad52=declaration52("fictional-independent-revision-evidence-declaration-desk",p51,p50);bad52[k]=val;r52=enc(bad52);assert check52(r52,pin(r52),want51,p51)=="held_scope"
assert check52(want52,p52,want50,p50)=="held_scope"
print("PEACE R52: independent revision evidence declaration, six controls held, unresolved.")

v53=json.loads((here/"r53_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw53=(here/"r52_revision_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw53)).encode()+b"\0"+raw53).hexdigest()==v53["parent_fixture_blob"]
assert v53["actual_people"]==0 and v53["actual_finance"] is v53["actual_notice_sent"] is v53["actual_approval"] is v53["actual_release"] is v53["empirical_peace_effect"] is None
def rev53(role,revision,decl_pin):
    return {"scope":"fictional-independent-revision-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v53["parent_fixture_blob"],"approval":None}
want53=enc(rev53("fictional-independent-evidence-declaration-revision-desk",2,p52));p53=pin(want53)
def check53(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want53 and digest==p53 and check52(prior,prior_digest,want51,p51)=="held_unresolved_review" else "held_scope"
assert check53(want53,p53,want52,p52)=="held_unresolved_review"
for k,val in (("role","fictional-independent-revision-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad53=rev53("fictional-independent-evidence-declaration-revision-desk",2,p52);bad53[k]=val;r53=enc(bad53);assert check53(r53,pin(r53),want52,p52)=="held_scope"
assert check53(want53,p53,want51,p51)=="held_scope"
print("PEACE R53: evidence declaration revision2, eight holds, unresolved.")

v54=json.loads((here/"r54_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw54=(here/"r53_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw54)).encode()+b"\0"+raw54).hexdigest()==v54["parent_fixture_blob"]
assert v54["actual_people"]==0 and v54["actual_finance"] is v54["actual_notice_sent"] is v54["actual_approval"] is v54["actual_release"] is v54["empirical_peace_effect"] is None
def receipt54(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v54["parent_fixture_blob"],"approval":None}
want54=enc(receipt54("fictional-independent-evidence-declaration-revision-receipt-desk",p53,p52));p54=pin(want54)
def check54(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want54 and digest==p54 and check53(prior,prior_digest,want52,p52)=="held_unresolved_review" else "held_scope"
assert check54(want54,p54,want53,p53)=="held_unresolved_review"
for k,val in (("role","fictional-independent-evidence-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad54=receipt54("fictional-independent-evidence-declaration-revision-receipt-desk",p53,p52);bad54[k]=val;r54=enc(bad54);assert check54(r54,pin(r54),want53,p53)=="held_scope"
assert check54(want54,p54,want52,p52)=="held_scope"
print("PEACE R54: independent evidence declaration revision receipt; six controls, unresolved.")

v55=json.loads((here/"r55_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw55=(here/"r54_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw55)).encode()+b"\0"+raw55).hexdigest()==v55["parent_fixture_blob"]
assert v55["actual_people"]==0 and v55["actual_finance"] is v55["actual_notice_sent"] is v55["actual_approval"] is v55["actual_release"] is v55["empirical_peace_effect"] is None
def evidence55(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v55["parent_fixture_blob"],"approval":None}
want55=enc(evidence55("fictional-independent-declaration-revision-receipt-evidence-desk",p54,p53));p55=pin(want55)
def check55(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want55 and digest==p55 and check54(prior,prior_digest,want53,p53)=="held_unresolved_review" else "held_scope"
assert check55(want55,p55,want54,p54)=="held_unresolved_review"
for k,val in (("role","fictional-independent-evidence-declaration-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad55=evidence55("fictional-independent-declaration-revision-receipt-evidence-desk",p54,p53);bad55[k]=val;r55=enc(bad55);assert check55(r55,pin(r55),want54,p54)=="held_scope"
assert check55(want55,p55,want53,p53)=="held_scope"
print("PEACE R55: separate receipt evidence, six holds, unresolved.")

v56=json.loads((here/"r56_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw56=(here/"r55_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw56)).encode()+b"\0"+raw56).hexdigest()==v56["parent_fixture_blob"]
assert v56["actual_people"]==0 and v56["actual_finance"] is v56["actual_notice_sent"] is v56["actual_approval"] is v56["actual_release"] is v56["empirical_peace_effect"] is None
def decl56(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-revision-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v56["parent_fixture_blob"],"approval":None}
want56=enc(decl56("fictional-independent-revision-receipt-evidence-declaration-desk",p55,p54));p56=pin(want56)
def check56(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want56 and digest==p56 and check55(prior,prior_digest,want54,p54)=="held_unresolved_review" else "held_scope"
assert check56(want56,p56,want55,p55)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-evidence-desk"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad56=decl56("fictional-independent-revision-receipt-evidence-declaration-desk",p55,p54);bad56[k]=val;r56=enc(bad56);assert check56(r56,pin(r56),want55,p55)=="held_scope"
assert check56(want56,p56,want54,p54)=="held_scope"
print("PEACE R56: independent receipt evidence declaration, six holds, unresolved.")

v57=json.loads((here/"r57_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw57=(here/"r56_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw57)).encode()+b"\0"+raw57).hexdigest()==v57["parent_fixture_blob"]
assert v57["actual_people"]==0 and v57["actual_finance"] is v57["actual_notice_sent"] is v57["actual_approval"] is v57["actual_release"] is v57["empirical_peace_effect"] is None
def rev57(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v57["parent_fixture_blob"],"approval":None}
want57=enc(rev57("fictional-independent-receipt-evidence-declaration-revision-desk",2,p56));p57=pin(want57)
def check57(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want57 and digest==p57 and check56(prior,prior_digest,want55,p55)=="held_unresolved_review" else "held_scope"
assert check57(want57,p57,want56,p56)=="held_unresolved_review"
for k,val in (("role","fictional-independent-revision-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad57=rev57("fictional-independent-receipt-evidence-declaration-revision-desk",2,p56);bad57[k]=val;r57=enc(bad57);assert check57(r57,pin(r57),want56,p56)=="held_scope"
assert check57(want57,p57,want55,p55)=="held_scope"
print("PEACE R57: independent declaration revision2, eight held, unresolved.")

v58=json.loads((here/"r58_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw58=(here/"r57_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw58)).encode()+b"\0"+raw58).hexdigest()==v58["parent_fixture_blob"]
assert v58["actual_people"]==0 and v58["actual_finance"] is v58["actual_notice_sent"] is v58["actual_approval"] is v58["actual_release"] is v58["empirical_peace_effect"] is None
def receipt58(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v58["parent_fixture_blob"],"approval":None}
want58=enc(receipt58("fictional-independent-declaration-revision-receipt-desk",p57,p56));p58=pin(want58)
def check58(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want58 and digest==p58 and check57(prior,prior_digest,want56,p56)=="held_unresolved_review" else "held_scope"
assert check58(want58,p58,want57,p57)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad58=receipt58("fictional-independent-declaration-revision-receipt-desk",p57,p56);bad58[k]=val;r58=enc(bad58);assert check58(r58,pin(r58),want57,p57)=="held_scope"
assert check58(want58,p58,want56,p56)=="held_scope"
print("PEACE R58: independent declaration revision receipt, six held, unresolved.")

v59=json.loads((here/"r59_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw59=(here/"r58_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw59)).encode()+b"\0"+raw59).hexdigest()==v59["parent_fixture_blob"]
assert v59["actual_people"]==0 and v59["actual_finance"] is v59["actual_notice_sent"] is v59["actual_approval"] is v59["actual_release"] is v59["empirical_peace_effect"] is None
def evidence59(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v59["parent_fixture_blob"],"approval":None}
want59=enc(evidence59("fictional-independent-declaration-revision-receipt-evidence-desk",p58,p57));p59=pin(want59)
def check59(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want59 and digest==p59 and check58(prior,prior_digest,want57,p57)=="held_unresolved_review" else "held_scope"
assert check59(want59,p59,want58,p58)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad59=evidence59("fictional-independent-declaration-revision-receipt-evidence-desk",p58,p57);bad59[k]=val;r59=enc(bad59);assert check59(r59,pin(r59),want58,p58)=="held_scope"
assert check59(want59,p59,want57,p57)=="held_scope"
print("PEACE R59: independent revision receipt evidence, six holds, unresolved.")

v60=json.loads((here/"r60_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw60=(here/"r59_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw60)).encode()+b"\0"+raw60).hexdigest()==v60["parent_fixture_blob"]
assert v60["actual_people"]==0 and v60["actual_finance"] is v60["actual_notice_sent"] is v60["actual_approval"] is v60["actual_release"] is v60["empirical_peace_effect"] is None
def decl60(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-revision-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v60["parent_fixture_blob"],"approval":None}
want60=enc(decl60("fictional-independent-revision-receipt-evidence-declaration-desk",p59,p58));p60=pin(want60)
def check60(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want60 and digest==p60 and check59(prior,prior_digest,want58,p58)=="held_unresolved_review" else "held_scope"
assert check60(want60,p60,want59,p59)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-evidence-desk"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad60=decl60("fictional-independent-revision-receipt-evidence-declaration-desk",p59,p58);bad60[k]=val;r60=enc(bad60);assert check60(r60,pin(r60),want59,p59)=="held_scope"
assert check60(want60,p60,want58,p58)=="held_scope"
print("PEACE R60: independent receipt evidence declaration, six holds, unresolved.")

v61=json.loads((here/"r61_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw61=(here/"r60_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw61)).encode()+b"\0"+raw61).hexdigest()==v61["parent_fixture_blob"]
assert v61["actual_people"]==0 and v61["actual_finance"] is v61["actual_notice_sent"] is v61["actual_approval"] is v61["actual_release"] is v61["empirical_peace_effect"] is None
def rev61(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v61["parent_fixture_blob"],"approval":None}
want61=enc(rev61("fictional-independent-receipt-evidence-declaration-revision-desk",2,p60));p61=pin(want61)
def check61(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want61 and digest==p61 and check60(prior,prior_digest,want59,p59)=="held_unresolved_review" else "held_scope"
assert check61(want61,p61,want60,p60)=="held_unresolved_review"
for k,val in (("role","fictional-independent-revision-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad61=rev61("fictional-independent-receipt-evidence-declaration-revision-desk",2,p60);bad61[k]=val;r61=enc(bad61);assert check61(r61,pin(r61),want60,p60)=="held_scope"
assert check61(want61,p61,want59,p59)=="held_scope"
print("PEACE R61: independent declaration revision2, eight held, unresolved.")

v62=json.loads((here/"r62_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw62=(here/"r61_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw62)).encode()+b"\0"+raw62).hexdigest()==v62["parent_fixture_blob"]
assert v62["actual_people"]==0 and v62["actual_finance"] is v62["actual_notice_sent"] is v62["actual_approval"] is v62["actual_release"] is v62["empirical_peace_effect"] is None
def receipt62(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v62["parent_fixture_blob"],"approval":None}
want62=enc(receipt62("fictional-independent-declaration-revision-receipt-desk",p61,p60));p62=pin(want62)
def check62(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want62 and digest==p62 and check61(prior,prior_digest,want60,p60)=="held_unresolved_review" else "held_scope"
assert check62(want62,p62,want61,p61)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad62=receipt62("fictional-independent-declaration-revision-receipt-desk",p61,p60);bad62[k]=val;r62=enc(bad62);assert check62(r62,pin(r62),want61,p61)=="held_scope"
assert check62(want62,p62,want60,p60)=="held_scope"
print("PEACE R62: independent declaration revision receipt, six holds, unresolved.")

v63=json.loads((here/"r63_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw63=(here/"r62_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw63)).encode()+b"\0"+raw63).hexdigest()==v63["parent_fixture_blob"]
assert v63["actual_people"]==0 and v63["actual_finance"] is v63["actual_notice_sent"] is v63["actual_approval"] is v63["actual_release"] is v63["empirical_peace_effect"] is None
def evidence63(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v63["parent_fixture_blob"],"approval":None}
want63=enc(evidence63("fictional-independent-declaration-revision-receipt-evidence-desk",p62,p61));p63=pin(want63)
def check63(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want63 and digest==p63 and check62(prior,prior_digest,want61,p61)=="held_unresolved_review" else "held_scope"
assert check63(want63,p63,want62,p62)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad63=evidence63("fictional-independent-declaration-revision-receipt-evidence-desk",p62,p61);bad63[k]=val;r63=enc(bad63);assert check63(r63,pin(r63),want62,p62)=="held_scope"
assert check63(want63,p63,want61,p61)=="held_scope"
print("PEACE R63: independent receipt evidence, six controls, unresolved.")

v64=json.loads((here/"r64_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw64=(here/"r63_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw64)).encode()+b"\0"+raw64).hexdigest()==v64["parent_fixture_blob"]
assert v64["actual_people"]==0 and v64["actual_finance"] is v64["actual_notice_sent"] is v64["actual_approval"] is v64["actual_release"] is v64["empirical_peace_effect"] is None
def decl64(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-revision-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v64["parent_fixture_blob"],"approval":None}
want64=enc(decl64("fictional-independent-revision-receipt-evidence-declaration-desk",p63,p62));p64=pin(want64)
def check64(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want64 and digest==p64 and check63(prior,prior_digest,want62,p62)=="held_unresolved_review" else "held_scope"
assert check64(want64,p64,want63,p63)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-evidence-desk"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad64=decl64("fictional-independent-revision-receipt-evidence-declaration-desk",p63,p62);bad64[k]=val;r64=enc(bad64);assert check64(r64,pin(r64),want63,p63)=="held_scope"
assert check64(want64,p64,want62,p62)=="held_scope"
print("PEACE R64: independent receipt evidence declaration, six holds, unresolved.")

v65=json.loads((here/"r65_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw65=(here/"r64_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw65)).encode()+b"\0"+raw65).hexdigest()==v65["parent_fixture_blob"]
assert v65["actual_people"]==0 and v65["actual_finance"] is v65["actual_notice_sent"] is v65["actual_approval"] is v65["actual_release"] is v65["empirical_peace_effect"] is None
def rev65(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v65["parent_fixture_blob"],"approval":None}
want65=enc(rev65("fictional-independent-receipt-evidence-declaration-revision-desk",2,p64));p65=pin(want65)
def check65(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want65 and digest==p65 and check64(prior,prior_digest,want63,p63)=="held_unresolved_review" else "held_scope"
assert check65(want65,p65,want64,p64)=="held_unresolved_review"
for k,val in (("role","fictional-independent-revision-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad65=rev65("fictional-independent-receipt-evidence-declaration-revision-desk",2,p64);bad65[k]=val;r65=enc(bad65);assert check65(r65,pin(r65),want64,p64)=="held_scope"
assert check65(want65,p65,want63,p63)=="held_scope"
print("PEACE R65: independent declaration revision2, eight held, unresolved.")

v66=json.loads((here/"r66_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw66=(here/"r65_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw66)).encode()+b"\0"+raw66).hexdigest()==v66["parent_fixture_blob"]
assert v66["actual_people"]==0 and v66["actual_finance"] is v66["actual_notice_sent"] is v66["actual_approval"] is v66["actual_release"] is v66["empirical_peace_effect"] is None
def receipt66(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v66["parent_fixture_blob"],"approval":None}
want66=enc(receipt66("fictional-independent-declaration-revision-receipt-desk",p65,p64));p66=pin(want66)
def check66(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want66 and digest==p66 and check65(prior,prior_digest,want64,p64)=="held_unresolved_review" else "held_scope"
assert check66(want66,p66,want65,p65)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad66=receipt66("fictional-independent-declaration-revision-receipt-desk",p65,p64);bad66[k]=val;r66=enc(bad66);assert check66(r66,pin(r66),want65,p65)=="held_scope"
assert check66(want66,p66,want64,p64)=="held_scope"
print("PEACE R66: independent declaration revision receipt, six holds, unresolved.")

v67=json.loads((here/"r67_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw67=(here/"r66_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw67)).encode()+b"\0"+raw67).hexdigest()==v67["parent_fixture_blob"]
assert v67["actual_people"]==0 and v67["actual_finance"] is v67["actual_notice_sent"] is v67["actual_approval"] is v67["actual_release"] is v67["empirical_peace_effect"] is None
def evidence67(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v67["parent_fixture_blob"],"approval":None}
want67=enc(evidence67("fictional-independent-declaration-revision-receipt-evidence-desk",p66,p65));p67=pin(want67)
def check67(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want67 and digest==p67 and check66(prior,prior_digest,want65,p65)=="held_unresolved_review" else "held_scope"
assert check67(want67,p67,want66,p66)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad67=evidence67("fictional-independent-declaration-revision-receipt-evidence-desk",p66,p65);bad67[k]=val;r67=enc(bad67);assert check67(r67,pin(r67),want66,p66)=="held_scope"
assert check67(want67,p67,want65,p65)=="held_scope"
print("PEACE R67: independent declaration revision receipt evidence, six holds, unresolved.")

v68=json.loads((here/"r68_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw68=(here/"r67_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw68)).encode()+b"\0"+raw68).hexdigest()==v68["parent_fixture_blob"]
assert v68["actual_people"]==0 and v68["actual_finance"] is v68["actual_notice_sent"] is v68["actual_approval"] is v68["actual_release"] is v68["empirical_peace_effect"] is None
def decl68(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v68["parent_fixture_blob"],"approval":None}
want68=enc(decl68("fictional-independent-receipt-evidence-declaration-desk",p67,p66));p68=pin(want68)
def check68(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want68 and digest==p68 and check67(prior,prior_digest,want66,p66)=="held_unresolved_review" else "held_scope"
assert check68(want68,p68,want67,p67)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-evidence-desk"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad68=decl68("fictional-independent-receipt-evidence-declaration-desk",p67,p66);bad68[k]=val;r68=enc(bad68);assert check68(r68,pin(r68),want67,p67)=="held_scope"
assert check68(want68,p68,want66,p66)=="held_scope"
print("PEACE R68: independent receipt evidence declaration, six holds, unresolved.")

v69=json.loads((here/"r69_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw69=(here/"r68_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw69)).encode()+b"\0"+raw69).hexdigest()==v69["parent_fixture_blob"]
assert v69["actual_people"]==0 and v69["actual_finance"] is v69["actual_notice_sent"] is v69["actual_approval"] is v69["actual_release"] is v69["empirical_peace_effect"] is None
def rev69(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v69["parent_fixture_blob"],"approval":None}
want69=enc(rev69("fictional-independent-receipt-evidence-declaration-revision-desk",2,p68));p69=pin(want69)
def check69(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want69 and digest==p69 and check68(prior,prior_digest,want67,p67)=="held_unresolved_review" else "held_scope"
assert check69(want69,p69,want68,p68)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad69=rev69("fictional-independent-receipt-evidence-declaration-revision-desk",2,p68);bad69[k]=val;r69=enc(bad69);assert check69(r69,pin(r69),want68,p68)=="held_scope"
assert check69(want69,p69,want67,p67)=="held_scope"
print("PEACE R69: independent declaration revision2, eight held, unresolved.")

v70=json.loads((here/"r70_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw70=(here/"r69_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw70)).encode()+b"\0"+raw70).hexdigest()==v70["parent_fixture_blob"]
assert v70["actual_people"]==0 and v70["actual_finance"] is v70["actual_notice_sent"] is v70["actual_approval"] is v70["actual_release"] is v70["empirical_peace_effect"] is None
def receipt70(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v70["parent_fixture_blob"],"approval":None}
want70=enc(receipt70("fictional-independent-declaration-revision-receipt-desk",p69,p68));p70=pin(want70)
def check70(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want70 and digest==p70 and check69(prior,prior_digest,want68,p68)=="held_unresolved_review" else "held_scope"
assert check70(want70,p70,want69,p69)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad70=receipt70("fictional-independent-declaration-revision-receipt-desk",p69,p68);bad70[k]=val;r70=enc(bad70);assert check70(r70,pin(r70),want69,p69)=="held_scope"
assert check70(want70,p70,want68,p68)=="held_scope"
print("PEACE R70: independent revision receipt, six holds, unresolved.")

v71=json.loads((here/"r71_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw71=(here/"r70_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw71)).encode()+b"\0"+raw71).hexdigest()==v71["parent_fixture_blob"]
assert v71["actual_people"]==0 and v71["actual_finance"] is v71["actual_notice_sent"] is v71["actual_approval"] is v71["actual_release"] is v71["empirical_peace_effect"] is None
def evidence71(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v71["parent_fixture_blob"],"approval":None}
want71=enc(evidence71("fictional-independent-declaration-revision-receipt-evidence-desk",p70,p69));p71=pin(want71)
def check71(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want71 and digest==p71 and check70(prior,prior_digest,want69,p69)=="held_unresolved_review" else "held_scope"
assert check71(want71,p71,want70,p70)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad71=evidence71("fictional-independent-declaration-revision-receipt-evidence-desk",p70,p69);bad71[k]=val;r71=enc(bad71);assert check71(r71,pin(r71),want70,p70)=="held_scope"
assert check71(want71,p71,want69,p69)=="held_scope"
print("PEACE R71: independent revision receipt evidence, six holds, unresolved.")

v72=json.loads((here/"r72_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw72=(here/"r71_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw72)).encode()+b"\0"+raw72).hexdigest()==v72["parent_fixture_blob"]
assert v72["actual_people"]==0 and v72["actual_finance"] is v72["actual_notice_sent"] is v72["actual_approval"] is v72["actual_release"] is v72["empirical_peace_effect"] is None
def decl72(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v72["parent_fixture_blob"],"approval":None}
want72=enc(decl72("fictional-independent-receipt-evidence-declaration-desk",p71,p70));p72=pin(want72)
def check72(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want72 and digest==p72 and check71(prior,prior_digest,want70,p70)=="held_unresolved_review" else "held_scope"
assert check72(want72,p72,want71,p71)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-evidence-desk"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad72=decl72("fictional-independent-receipt-evidence-declaration-desk",p71,p70);bad72[k]=val;r72=enc(bad72);assert check72(r72,pin(r72),want71,p71)=="held_scope"
assert check72(want72,p72,want70,p70)=="held_scope"
print("PEACE R72: independent receipt evidence declaration, six holds, unresolved.")

v73=json.loads((here/"r73_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw73=(here/"r72_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw73)).encode()+b"\0"+raw73).hexdigest()==v73["parent_fixture_blob"]
assert v73["actual_people"]==0 and v73["actual_finance"] is v73["actual_notice_sent"] is v73["actual_approval"] is v73["actual_release"] is v73["empirical_peace_effect"] is None
def rev73(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v73["parent_fixture_blob"],"approval":None}
want73=enc(rev73("fictional-independent-receipt-evidence-declaration-revision-desk",2,p72));p73=pin(want73)
def check73(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want73 and digest==p73 and check72(prior,prior_digest,want71,p71)=="held_unresolved_review" else "held_scope"
assert check73(want73,p73,want72,p72)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad73=rev73("fictional-independent-receipt-evidence-declaration-revision-desk",2,p72);bad73[k]=val;r73=enc(bad73);assert check73(r73,pin(r73),want72,p72)=="held_scope"
assert check73(want73,p73,want71,p71)=="held_scope"
print("PEACE R73: independent declaration revision2, eight held, unresolved.")

v74=json.loads((here/"r74_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw74=(here/"r73_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw74)).encode()+b"\0"+raw74).hexdigest()==v74["parent_fixture_blob"]
assert v74["actual_people"]==0 and v74["actual_finance"] is v74["actual_notice_sent"] is v74["actual_approval"] is v74["actual_release"] is v74["empirical_peace_effect"] is None
def receipt74(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v74["parent_fixture_blob"],"approval":None}
want74=enc(receipt74("fictional-independent-declaration-revision-receipt-desk",p73,p72));p74=pin(want74)
def check74(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want74 and digest==p74 and check73(prior,prior_digest,want72,p72)=="held_unresolved_review" else "held_scope"
assert check74(want74,p74,want73,p73)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad74=receipt74("fictional-independent-declaration-revision-receipt-desk",p73,p72);bad74[k]=val;r74=enc(bad74);assert check74(r74,pin(r74),want73,p73)=="held_scope"
assert check74(want74,p74,want72,p72)=="held_scope"
print("PEACE R74: independent revision receipt, six holds, unresolved.")

v75=json.loads((here/"r75_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw75=(here/"r74_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw75)).encode()+b"\0"+raw75).hexdigest()==v75["parent_fixture_blob"]
assert v75["actual_people"]==0 and v75["actual_finance"] is v75["actual_notice_sent"] is v75["actual_approval"] is v75["actual_release"] is v75["empirical_peace_effect"] is None
def evidence75(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v75["parent_fixture_blob"],"approval":None}
want75=enc(evidence75("fictional-independent-declaration-revision-receipt-evidence-desk",p74,p73));p75=pin(want75)
def check75(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want75 and digest==p75 and check74(prior,prior_digest,want73,p73)=="held_unresolved_review" else "held_scope"
assert check75(want75,p75,want74,p74)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad75=evidence75("fictional-independent-declaration-revision-receipt-evidence-desk",p74,p73);bad75[k]=val;r75=enc(bad75);assert check75(r75,pin(r75),want74,p74)=="held_scope"
assert check75(want75,p75,want73,p73)=="held_scope"
print("PEACE R75: independent revision receipt evidence, six holds, unresolved.")

v76=json.loads((here/"r76_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw76=(here/"r75_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw76)).encode()+b"\0"+raw76).hexdigest()==v76["parent_fixture_blob"]
assert v76["actual_people"]==0 and v76["actual_finance"] is v76["actual_notice_sent"] is v76["actual_approval"] is v76["actual_release"] is v76["empirical_peace_effect"] is None
def decl76(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v76["parent_fixture_blob"],"approval":None}
want76=enc(decl76("fictional-independent-receipt-evidence-declaration-desk",p75,p74));p76=pin(want76)
def check76(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want76 and digest==p76 and check75(prior,prior_digest,want74,p74)=="held_unresolved_review" else "held_scope"
assert check76(want76,p76,want75,p75)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-evidence-desk"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad76=decl76("fictional-independent-receipt-evidence-declaration-desk",p75,p74);bad76[k]=val;r76=enc(bad76);assert check76(r76,pin(r76),want75,p75)=="held_scope"
assert check76(want76,p76,want74,p74)=="held_scope"
print("PEACE R76: independent receipt evidence declaration, six holds, unresolved.")

v77=json.loads((here/"r77_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw77=(here/"r76_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw77)).encode()+b"\0"+raw77).hexdigest()==v77["parent_fixture_blob"]
assert v77["actual_people"]==0 and v77["actual_finance"] is v77["actual_notice_sent"] is v77["actual_approval"] is v77["actual_release"] is v77["empirical_peace_effect"] is None
def rev77(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v77["parent_fixture_blob"],"approval":None}
want77=enc(rev77("fictional-independent-receipt-evidence-declaration-revision-desk",2,p76));p77=pin(want77)
def check77(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want77 and digest==p77 and check76(prior,prior_digest,want75,p75)=="held_unresolved_review" else "held_scope"
assert check77(want77,p77,want76,p76)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad77=rev77("fictional-independent-receipt-evidence-declaration-revision-desk",2,p76);bad77[k]=val;r77=enc(bad77);assert check77(r77,pin(r77),want76,p76)=="held_scope"
assert check77(want77,p77,want75,p75)=="held_scope"
print("PEACE R77: independent declaration revision2, eight held, unresolved.")

v78=json.loads((here/"r78_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw78=(here/"r77_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw78)).encode()+b"\0"+raw78).hexdigest()==v78["parent_fixture_blob"]
assert v78["actual_people"]==0 and v78["actual_finance"] is v78["actual_notice_sent"] is v78["actual_approval"] is v78["actual_release"] is v78["empirical_peace_effect"] is None
def receipt78(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v78["parent_fixture_blob"],"approval":None}
want78=enc(receipt78("fictional-independent-declaration-revision-receipt-desk",p77,p76));p78=pin(want78)
def check78(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want78 and digest==p78 and check77(prior,prior_digest,want76,p76)=="held_unresolved_review" else "held_scope"
assert check78(want78,p78,want77,p77)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-revision-desk"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad78=receipt78("fictional-independent-declaration-revision-receipt-desk",p77,p76);bad78[k]=val;r78=enc(bad78);assert check78(r78,pin(r78),want77,p77)=="held_scope"
assert check78(want78,p78,want76,p76)=="held_scope"
print("PEACE R78: independent revision receipt, six holds, unresolved.")

v79=json.loads((here/"r79_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw79=(here/"r78_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw79)).encode()+b"\0"+raw79).hexdigest()==v79["parent_fixture_blob"]
assert v79["actual_people"]==0 and v79["actual_finance"] is v79["actual_notice_sent"] is v79["actual_approval"] is v79["actual_release"] is v79["empirical_peace_effect"] is None
def evidence79(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v79["parent_fixture_blob"],"approval":None}
want79=enc(evidence79("fictional-independent-declaration-revision-receipt-evidence-desk",p78,p77));p79=pin(want79)
def check79(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want79 and digest==p79 and check78(prior,prior_digest,want77,p77)=="held_unresolved_review" else "held_scope"
assert check79(want79,p79,want78,p78)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-desk"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad79=evidence79("fictional-independent-declaration-revision-receipt-evidence-desk",p78,p77);bad79[k]=val;r79=enc(bad79);assert check79(r79,pin(r79),want78,p78)=="held_scope"
assert check79(want79,p79,want77,p77)=="held_scope"
print("PEACE R79: independent revision receipt evidence, six holds, unresolved.")

v80=json.loads((here/"r80_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw80=(here/"r79_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw80)).encode()+b"\0"+raw80).hexdigest()==v80["parent_fixture_blob"]
assert v80["actual_people"]==0 and v80["actual_finance"] is v80["actual_notice_sent"] is v80["actual_approval"] is v80["actual_release"] is v80["empirical_peace_effect"] is None
def decl80(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v80["parent_fixture_blob"],"approval":None}
want80=enc(decl80("fictional-independent-receipt-evidence-declaration-desk",p79,p78));p80=pin(want80)
def check80(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want80 and digest==p80 and check79(prior,prior_digest,want78,p78)=="held_unresolved_review" else "held_scope"
assert check80(want80,p80,want79,p79)=="held_unresolved_review"
for k,val in (("role","fictional-independent-declaration-revision-receipt-evidence-desk"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad80=decl80("fictional-independent-receipt-evidence-declaration-desk",p79,p78);bad80[k]=val;r80=enc(bad80);assert check80(r80,pin(r80),want79,p79)=="held_scope"
assert check80(want80,p80,want78,p78)=="held_scope"
print("PEACE R80: independent receipt evidence declaration, six holds, unresolved.")

v81=json.loads((here/"r81_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw81=(here/"r80_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw81)).encode()+b"\0"+raw81).hexdigest()==v81["parent_fixture_blob"]
assert v81["actual_people"]==0 and v81["actual_finance"] is v81["actual_notice_sent"] is v81["actual_approval"] is v81["actual_release"] is v81["empirical_peace_effect"] is None
def rev81(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v81["parent_fixture_blob"],"approval":None}
want81=enc(rev81("fictional-independent-receipt-evidence-declaration-revision-desk",2,p80));p81=pin(want81)
def check81(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want81 and digest==p81 and check80(prior,prior_digest,want79,p79)=="held_unresolved_review" else "held_scope"
assert check81(want81,p81,want80,p80)=="held_unresolved_review"
for k,val in (("role","fictional-independent-receipt-evidence-declaration-desk"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad81=rev81("fictional-independent-receipt-evidence-declaration-revision-desk",2,p80);bad81[k]=val;r81=enc(bad81);assert check81(r81,pin(r81),want80,p80)=="held_scope"
assert check81(want81,p81,want79,p79)=="held_scope"
print("PEACE R81: independent declaration revision2, eight held, unresolved.")

v82=json.loads((here/"r82_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw82=(here/"r81_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw82)).encode()+b"\0"+raw82).hexdigest()==v82["parent_fixture_blob"]
assert v82["actual_people"]==0 and v82["actual_finance"] is v82["actual_notice_sent"] is v82["actual_approval"] is v82["actual_release"] is v82["empirical_peace_effect"] is None
def receipt82(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v82["parent_fixture_blob"],"approval":None}
want82=enc(receipt82("fictional-independent-declaration-revision-receipt-desk",p81,p80));p82=pin(want82)
def check82(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want82 and digest==p82 and check81(prior,prior_digest,want80,p80)=="held_unresolved_review" else "held_scope"
assert check82(want82,p82,want81,p81)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad82=receipt82("fictional-independent-declaration-revision-receipt-desk",p81,p80);bad82[k]=val;r82=enc(bad82);assert check82(r82,pin(r82),want81,p81)=="held_scope"
assert check82(want82,p82,want80,p80)=="held_scope"
print("PEACE R82: independent revision receipt, six held, unresolved.")

v83=json.loads((here/"r83_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw83=(here/"r82_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw83)).encode()+b"\0"+raw83).hexdigest()==v83["parent_fixture_blob"]
assert v83["actual_people"]==0 and v83["actual_finance"] is v83["actual_notice_sent"] is v83["actual_approval"] is v83["actual_release"] is v83["empirical_peace_effect"] is None
def evidence83(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v83["parent_fixture_blob"],"approval":None}
want83=enc(evidence83("fictional-independent-declaration-revision-receipt-evidence-desk",p82,p81));p83=pin(want83)
def check83(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want83 and digest==p83 and check82(prior,prior_digest,want81,p81)=="held_unresolved_review" else "held_scope"
assert check83(want83,p83,want82,p82)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad83=evidence83("fictional-independent-declaration-revision-receipt-evidence-desk",p82,p81);bad83[k]=val;r83=enc(bad83);assert check83(r83,pin(r83),want82,p82)=="held_scope"
assert check83(want83,p83,want81,p81)=="held_scope"
print("PEACE R83: independent revision receipt evidence, six held, unresolved.")

v84=json.loads((here/"r84_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw84=(here/"r83_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw84)).encode()+b"\0"+raw84).hexdigest()==v84["parent_fixture_blob"]
assert v84["actual_people"]==0 and v84["actual_finance"] is v84["actual_notice_sent"] is v84["actual_approval"] is v84["actual_release"] is v84["empirical_peace_effect"] is None
def decl84(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v84["parent_fixture_blob"],"approval":None}
want84=enc(decl84("fictional-independent-receipt-evidence-declaration-desk",p83,p82));p84=pin(want84)
def check84(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want84 and digest==p84 and check83(prior,prior_digest,want82,p82)=="held_unresolved_review" else "held_scope"
assert check84(want84,p84,want83,p83)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad84=decl84("fictional-independent-receipt-evidence-declaration-desk",p83,p82);bad84[k]=val;r84=enc(bad84);assert check84(r84,pin(r84),want83,p83)=="held_scope"
assert check84(want84,p84,want82,p82)=="held_scope"
print("PEACE R84: independent evidence declaration, six held, unresolved.")

v85=json.loads((here/"r85_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw85=(here/"r84_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw85)).encode()+b"\0"+raw85).hexdigest()==v85["parent_fixture_blob"]
assert v85["actual_people"]==0 and v85["actual_finance"] is v85["actual_notice_sent"] is v85["actual_approval"] is v85["actual_release"] is v85["empirical_peace_effect"] is None
def rev85(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v85["parent_fixture_blob"],"approval":None}
want85=enc(rev85("fictional-independent-receipt-evidence-declaration-revision-desk",2,p84));p85=pin(want85)
def check85(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want85 and digest==p85 and check84(prior,prior_digest,want83,p83)=="held_unresolved_review" else "held_scope"
assert check85(want85,p85,want84,p84)=="held_unresolved_review"
for k,val in (("role","requester"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad85=rev85("fictional-independent-receipt-evidence-declaration-revision-desk",2,p84);bad85[k]=val;r85=enc(bad85);assert check85(r85,pin(r85),want84,p84)=="held_scope"
assert check85(want85,p85,want83,p83)=="held_scope"
print("PEACE R85: independent declaration revision2, eight held, unresolved.")

v86=json.loads((here/"r86_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw86=(here/"r85_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw86)).encode()+b"\0"+raw86).hexdigest()==v86["parent_fixture_blob"]
assert v86["actual_people"]==0 and v86["actual_finance"] is v86["actual_notice_sent"] is v86["actual_approval"] is v86["actual_release"] is v86["empirical_peace_effect"] is None
def receipt86(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v86["parent_fixture_blob"],"approval":None}
want86=enc(receipt86("fictional-independent-declaration-revision-receipt-desk",p85,p84));p86=pin(want86)
def check86(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want86 and digest==p86 and check85(prior,prior_digest,want84,p84)=="held_unresolved_review" else "held_scope"
assert check86(want86,p86,want85,p85)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad86=receipt86("fictional-independent-declaration-revision-receipt-desk",p85,p84);bad86[k]=val;r86=enc(bad86);assert check86(r86,pin(r86),want85,p85)=="held_scope"
assert check86(want86,p86,want84,p84)=="held_scope"
print("PEACE R86: independent revision receipt, six held, unresolved.")

v87=json.loads((here/"r87_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw87=(here/"r86_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw87)).encode()+b"\0"+raw87).hexdigest()==v87["parent_fixture_blob"]
assert v87["actual_people"]==0 and v87["actual_finance"] is v87["actual_notice_sent"] is v87["actual_approval"] is v87["actual_release"] is v87["empirical_peace_effect"] is None
def evidence87(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v87["parent_fixture_blob"],"approval":None}
want87=enc(evidence87("fictional-independent-declaration-revision-receipt-evidence-desk",p86,p85));p87=pin(want87)
def check87(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want87 and digest==p87 and check86(prior,prior_digest,want85,p85)=="held_unresolved_review" else "held_scope"
assert check87(want87,p87,want86,p86)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad87=evidence87("fictional-independent-declaration-revision-receipt-evidence-desk",p86,p85);bad87[k]=val;r87=enc(bad87);assert check87(r87,pin(r87),want86,p86)=="held_scope"
assert check87(want87,p87,want85,p85)=="held_scope"
print("PEACE R87: independent revision receipt evidence, six held, unresolved.")

v88=json.loads((here/"r88_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw88=(here/"r87_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw88)).encode()+b"\0"+raw88).hexdigest()==v88["parent_fixture_blob"]
assert v88["actual_people"]==0 and v88["actual_finance"] is v88["actual_notice_sent"] is v88["actual_approval"] is v88["actual_release"] is v88["empirical_peace_effect"] is None
def decl88(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v88["parent_fixture_blob"],"approval":None}
want88=enc(decl88("fictional-independent-receipt-evidence-declaration-desk",p87,p86));p88=pin(want88)
def check88(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want88 and digest==p88 and check87(prior,prior_digest,want86,p86)=="held_unresolved_review" else "held_scope"
assert check88(want88,p88,want87,p87)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad88=decl88("fictional-independent-receipt-evidence-declaration-desk",p87,p86);bad88[k]=val;r88=enc(bad88);assert check88(r88,pin(r88),want87,p87)=="held_scope"
assert check88(want88,p88,want86,p86)=="held_scope"
print("PEACE R88: independent evidence declaration, six held, unresolved.")

v89=json.loads((here/"r89_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw89=(here/"r88_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw89)).encode()+b"\0"+raw89).hexdigest()==v89["parent_fixture_blob"]
assert v89["actual_people"]==0 and v89["actual_finance"] is v89["actual_notice_sent"] is v89["actual_approval"] is v89["actual_release"] is v89["empirical_peace_effect"] is None
def rev89(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v89["parent_fixture_blob"],"approval":None}
want89=enc(rev89("fictional-independent-receipt-evidence-declaration-revision-desk",2,p88));p89=pin(want89)
def check89(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want89 and digest==p89 and check88(prior,prior_digest,want87,p87)=="held_unresolved_review" else "held_scope"
assert check89(want89,p89,want88,p88)=="held_unresolved_review"
for k,val in (("role","requester"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad89=rev89("fictional-independent-receipt-evidence-declaration-revision-desk",2,p88);bad89[k]=val;r89=enc(bad89);assert check89(r89,pin(r89),want88,p88)=="held_scope"
assert check89(want89,p89,want87,p87)=="held_scope"
print("PEACE R89: independent declaration revision2, eight held, unresolved.")

v90=json.loads((here/"r90_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw90=(here/"r89_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw90)).encode()+b"\0"+raw90).hexdigest()==v90["parent_fixture_blob"]
assert v90["actual_people"]==0 and v90["actual_finance"] is v90["actual_notice_sent"] is v90["actual_approval"] is v90["actual_release"] is v90["empirical_peace_effect"] is None
def receipt90(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v90["parent_fixture_blob"],"approval":None}
want90=enc(receipt90("fictional-independent-declaration-revision-receipt-desk",p89,p88));p90=pin(want90)
def check90(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want90 and digest==p90 and check89(prior,prior_digest,want88,p88)=="held_unresolved_review" else "held_scope"
assert check90(want90,p90,want89,p89)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad90=receipt90("fictional-independent-declaration-revision-receipt-desk",p89,p88);bad90[k]=val;r90=enc(bad90);assert check90(r90,pin(r90),want89,p89)=="held_scope"
assert check90(want90,p90,want88,p88)=="held_scope"
print("PEACE R90: independent revision receipt, six held, unresolved.")

v91=json.loads((here/"r91_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw91=(here/"r90_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw91)).encode()+b"\0"+raw91).hexdigest()==v91["parent_fixture_blob"]
assert v91["actual_people"]==0 and v91["actual_finance"] is v91["actual_notice_sent"] is v91["actual_approval"] is v91["actual_release"] is v91["empirical_peace_effect"] is None
def evidence91(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v91["parent_fixture_blob"],"approval":None}
want91=enc(evidence91("fictional-independent-declaration-revision-receipt-evidence-desk",p90,p89));p91=pin(want91)
def check91(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want91 and digest==p91 and check90(prior,prior_digest,want89,p89)=="held_unresolved_review" else "held_scope"
assert check91(want91,p91,want90,p90)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad91=evidence91("fictional-independent-declaration-revision-receipt-evidence-desk",p90,p89);bad91[k]=val;r91=enc(bad91);assert check91(r91,pin(r91),want90,p90)=="held_scope"
assert check91(want91,p91,want89,p89)=="held_scope"
print("PEACE R91: independent revision receipt evidence, six held, unresolved.")

v92=json.loads((here/"r92_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw92=(here/"r91_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw92)).encode()+b"\0"+raw92).hexdigest()==v92["parent_fixture_blob"]
assert v92["actual_people"]==0 and v92["actual_finance"] is v92["actual_notice_sent"] is v92["actual_approval"] is v92["actual_release"] is v92["empirical_peace_effect"] is None
def decl92(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v92["parent_fixture_blob"],"approval":None}
want92=enc(decl92("fictional-independent-receipt-evidence-declaration-desk",p91,p90));p92=pin(want92)
def check92(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want92 and digest==p92 and check91(prior,prior_digest,want90,p90)=="held_unresolved_review" else "held_scope"
assert check92(want92,p92,want91,p91)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad92=decl92("fictional-independent-receipt-evidence-declaration-desk",p91,p90);bad92[k]=val;r92=enc(bad92);assert check92(r92,pin(r92),want91,p91)=="held_scope"
assert check92(want92,p92,want90,p90)=="held_scope"
print("PEACE R92: independent evidence declaration, six held, unresolved.")

v93=json.loads((here/"r93_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw93=(here/"r92_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw93)).encode()+b"\0"+raw93).hexdigest()==v93["parent_fixture_blob"]
assert v93["actual_people"]==0 and v93["actual_finance"] is v93["actual_notice_sent"] is v93["actual_approval"] is v93["actual_release"] is v93["empirical_peace_effect"] is None
def rev93(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v93["parent_fixture_blob"],"approval":None}
want93=enc(rev93("fictional-independent-receipt-evidence-declaration-revision-desk",2,p92));p93=pin(want93)
def check93(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want93 and digest==p93 and check92(prior,prior_digest,want91,p91)=="held_unresolved_review" else "held_scope"
assert check93(want93,p93,want92,p92)=="held_unresolved_review"
for k,val in (("role","requester"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad93=rev93("fictional-independent-receipt-evidence-declaration-revision-desk",2,p92);bad93[k]=val;r93=enc(bad93);assert check93(r93,pin(r93),want92,p92)=="held_scope"
assert check93(want93,p93,want91,p91)=="held_scope"
print("PEACE R93: independent declaration revision2, eight held, unresolved.")

v94=json.loads((here/"r94_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw94=(here/"r93_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw94)).encode()+b"\0"+raw94).hexdigest()==v94["parent_fixture_blob"]
assert v94["actual_people"]==0 and v94["actual_finance"] is v94["actual_notice_sent"] is v94["actual_approval"] is v94["actual_release"] is v94["empirical_peace_effect"] is None
def receipt94(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v94["parent_fixture_blob"],"approval":None}
want94=enc(receipt94("fictional-independent-declaration-revision-receipt-desk",p93,p92));p94=pin(want94)
def check94(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want94 and digest==p94 and check93(prior,prior_digest,want92,p92)=="held_unresolved_review" else "held_scope"
assert check94(want94,p94,want93,p93)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad94=receipt94("fictional-independent-declaration-revision-receipt-desk",p93,p92);bad94[k]=val;r94=enc(bad94);assert check94(r94,pin(r94),want93,p93)=="held_scope"
assert check94(want94,p94,want92,p92)=="held_scope"
print("PEACE R94: independent revision receipt, six held, unresolved.")

v95=json.loads((here/"r95_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw95=(here/"r94_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw95)).encode()+b"\0"+raw95).hexdigest()==v95["parent_fixture_blob"]
assert v95["actual_people"]==0 and v95["actual_finance"] is v95["actual_notice_sent"] is v95["actual_approval"] is v95["actual_release"] is v95["empirical_peace_effect"] is None
def evidence95(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v95["parent_fixture_blob"],"approval":None}
want95=enc(evidence95("fictional-independent-declaration-revision-receipt-evidence-desk",p94,p93));p95=pin(want95)
def check95(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want95 and digest==p95 and check94(prior,prior_digest,want93,p93)=="held_unresolved_review" else "held_scope"
assert check95(want95,p95,want94,p94)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad95=evidence95("fictional-independent-declaration-revision-receipt-evidence-desk",p94,p93);bad95[k]=val;r95=enc(bad95);assert check95(r95,pin(r95),want94,p94)=="held_scope"
assert check95(want95,p95,want93,p93)=="held_scope"
print("PEACE R95: independent revision receipt evidence, six held, unresolved.")

v96=json.loads((here/"r96_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw96=(here/"r95_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw96)).encode()+b"\0"+raw96).hexdigest()==v96["parent_fixture_blob"]
assert v96["actual_people"]==0 and v96["actual_finance"] is v96["actual_notice_sent"] is v96["actual_approval"] is v96["actual_release"] is v96["empirical_peace_effect"] is None
def decl96(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v96["parent_fixture_blob"],"approval":None}
want96=enc(decl96("fictional-independent-receipt-evidence-declaration-desk",p95,p94));p96=pin(want96)
def check96(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want96 and digest==p96 and check95(prior,prior_digest,want94,p94)=="held_unresolved_review" else "held_scope"
assert check96(want96,p96,want95,p95)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad96=decl96("fictional-independent-receipt-evidence-declaration-desk",p95,p94);bad96[k]=val;r96=enc(bad96);assert check96(r96,pin(r96),want95,p95)=="held_scope"
assert check96(want96,p96,want94,p94)=="held_scope"
print("PEACE R96: independent evidence declaration, six held, unresolved.")

v97=json.loads((here/"r97_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw97=(here/"r96_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw97)).encode()+b"\0"+raw97).hexdigest()==v97["parent_fixture_blob"]
assert v97["actual_people"]==0 and v97["actual_finance"] is v97["actual_approval"] is v97["empirical_peace_effect"] is None
def rev97(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v97["parent_fixture_blob"],"approval":None}
want97=enc(rev97("fictional-independent-receipt-evidence-declaration-revision-desk",2,p96));p97=pin(want97)
def check97(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want97 and digest==p97 and check96(prior,prior_digest,want95,p95)=="held_unresolved_review" else "held_scope"
assert check97(want97,p97,want96,p96)=="held_unresolved_review"
for k,val in (("role","requester"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad97=rev97("fictional-independent-receipt-evidence-declaration-revision-desk",2,p96);bad97[k]=val;r97=enc(bad97);assert check97(r97,pin(r97),want96,p96)=="held_scope"
assert check97(want97,p97,want95,p95)=="held_scope"
print("PEACE R97: eight held, unresolved.")

v98=json.loads((here/"r98_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw98=(here/"r97_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw98)).encode()+b"\0"+raw98).hexdigest()==v98["parent_fixture_blob"]
assert v98["actual_people"]==0 and v98["actual_finance"] is v98["actual_approval"] is v98["empirical_peace_effect"] is None
def receipt98(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v98["parent_fixture_blob"],"approval":None}
want98=enc(receipt98("fictional-independent-declaration-revision-receipt-desk",p97,p96));p98=pin(want98)
def check98(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want98 and digest==p98 and check97(prior,prior_digest,want96,p96)=="held_unresolved_review" else "held_scope"
assert check98(want98,p98,want97,p97)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad98=receipt98("fictional-independent-declaration-revision-receipt-desk",p97,p96);bad98[k]=val;r98=enc(bad98);assert check98(r98,pin(r98),want97,p97)=="held_scope"
assert check98(want98,p98,want96,p96)=="held_scope"
print("PEACE R98: six held, unresolved.")

v99=json.loads((here/"r99_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw99=(here/"r98_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw99)).encode()+b"\0"+raw99).hexdigest()==v99["parent_fixture_blob"]
assert v99["actual_people"]==0 and v99["actual_finance"] is v99["actual_approval"] is v99["empirical_peace_effect"] is None
def evidence99(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v99["parent_fixture_blob"],"approval":None}
want99=enc(evidence99("fictional-independent-declaration-revision-receipt-evidence-desk",p98,p97));p99=pin(want99)
def check99(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want99 and digest==p99 and check98(prior,prior_digest,want97,p97)=="held_unresolved_review" else "held_scope"
assert check99(want99,p99,want98,p98)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad99=evidence99("fictional-independent-declaration-revision-receipt-evidence-desk",p98,p97);bad99[k]=val;r99=enc(bad99);assert check99(r99,pin(r99),want98,p98)=="held_scope"
assert check99(want99,p99,want97,p97)=="held_scope"
print("PEACE R99: six held, unresolved.")

v100=json.loads((here/"r100_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw100=(here/"r99_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw100)).encode()+b"\0"+raw100).hexdigest()==v100["parent_fixture_blob"]
assert v100["actual_people"]==0 and v100["actual_finance"] is v100["actual_approval"] is v100["empirical_peace_effect"] is None
def decl100(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v100["parent_fixture_blob"],"approval":None}
want100=enc(decl100("fictional-independent-receipt-evidence-declaration-desk",p99,p98));p100=pin(want100)
def check100(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want100 and digest==p100 and check99(prior,prior_digest,want98,p98)=="held_unresolved_review" else "held_scope"
assert check100(want100,p100,want99,p99)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad100=decl100("fictional-independent-receipt-evidence-declaration-desk",p99,p98);bad100[k]=val;r100=enc(bad100);assert check100(r100,pin(r100),want99,p99)=="held_scope"
assert check100(want100,p100,want98,p98)=="held_scope"
print("PEACE R100: six held, unresolved.")

v101=json.loads((here/"r101_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw101=(here/"r100_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw101)).encode()+b"\0"+raw101).hexdigest()==v101["parent_fixture_blob"]
assert v101["actual_people"]==0 and v101["actual_finance"] is v101["actual_approval"] is v101["empirical_peace_effect"] is None
def rev101(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":v101["parent_fixture_blob"],"approval":None}
want101=enc(rev101("fictional-independent-receipt-evidence-declaration-revision-desk",2,p100));p101=pin(want101)
def check101(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want101 and digest==p101 and check100(prior,prior_digest,want99,p99)=="held_unresolved_review" else "held_scope"
assert check101(want101,p101,want100,p100)=="held_unresolved_review"
for k,val in (("role","requester"),("revision",1),("revision",3),("revision",True),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad101=rev101("fictional-independent-receipt-evidence-declaration-revision-desk",2,p100);bad101[k]=val;r101=enc(bad101);assert check101(r101,pin(r101),want100,p100)=="held_scope"
assert check101(want101,p101,want99,p99)=="held_scope"
print("PEACE R101: eight held, unresolved.")

v102=json.loads((here/"r102_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw102=(here/"r101_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw102)).encode()+b"\0"+raw102).hexdigest()==v102["parent_fixture_blob"]
assert v102["actual_people"]==0 and v102["actual_finance"] is v102["actual_approval"] is v102["empirical_peace_effect"] is None
def receipt102(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v102["parent_fixture_blob"],"approval":None}
want102=enc(receipt102("fictional-independent-declaration-revision-receipt-desk",p101,p100));p102=pin(want102)
def check102(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want102 and digest==p102 and check101(prior,prior_digest,want100,p100)=="held_unresolved_review" else "held_scope"
assert check102(want102,p102,want101,p101)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad102=receipt102("fictional-independent-declaration-revision-receipt-desk",p101,p100);bad102[k]=val;r102=enc(bad102);assert check102(r102,pin(r102),want101,p101)=="held_scope"
assert check102(want102,p102,want100,p100)=="held_scope"
print("PEACE R102: six held, unresolved.")

v103=json.loads((here/"r103_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw103=(here/"r102_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw103)).encode()+b"\0"+raw103).hexdigest()==v103["parent_fixture_blob"]
assert v103["actual_people"]==0 and v103["actual_finance"] is v103["actual_approval"] is v103["empirical_peace_effect"] is None
def evidence103(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v103["parent_fixture_blob"],"approval":None}
want103=enc(evidence103("fictional-independent-declaration-revision-receipt-evidence-desk",p102,p101));p103=pin(want103)
def check103(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want103 and digest==p103 and check102(prior,prior_digest,want101,p101)=="held_unresolved_review" else "held_scope"
assert check103(want103,p103,want102,p102)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad103=evidence103("fictional-independent-declaration-revision-receipt-evidence-desk",p102,p101);bad103[k]=val;r103=enc(bad103);assert check103(r103,pin(r103),want102,p102)=="held_scope"
assert check103(want103,p103,want101,p101)=="held_scope"
print("PEACE R103: six held, unresolved.")

v104=json.loads((here/"r104_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw104=(here/"r103_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw104)).encode()+b"\0"+raw104).hexdigest()==v104["parent_fixture_blob"]
assert v104["actual_people"]==0 and v104["actual_finance"] is v104["actual_approval"] is v104["empirical_peace_effect"] is None
def decl104(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v104["parent_fixture_blob"],"approval":None}
want104=enc(decl104("fictional-independent-receipt-evidence-declaration-desk",p103,p102));p104=pin(want104)
def check104(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want104 and digest==p104 and check103(prior,prior_digest,want102,p102)=="held_unresolved_review" else "held_scope"
assert check104(want104,p104,want103,p103)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad104=decl104("fictional-independent-receipt-evidence-declaration-desk",p103,p102);bad104[k]=val;r104=enc(bad104);assert check104(r104,pin(r104),want103,p103)=="held_scope"
assert check104(want104,p104,want102,p102)=="held_scope"
print("PEACE R104: six held, unresolved.")

v105=json.loads((here/"r105_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw105=(here/"r104_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw105)).encode()+b"\0"+raw105).hexdigest()==v105["parent_fixture_blob"]
assert v105["actual_people"]==0 and v105["actual_finance"] is v105["actual_approval"] is v105["empirical_peace_effect"] is None
def revision105(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v105["parent_fixture_blob"],"approval":None}
want105=enc(revision105("fictional-independent-evidence-declaration-revision-desk",p104,8));p105=pin(want105)
def check105(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want105 and digest==p105 and check104(prior,prior_digest,want103,p103)=="held_unresolved_review" else "held_scope"
assert check105(want105,p105,want104,p104)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",7),("revision",True),("source","wrong"),("approval",True)):
    bad105=revision105("fictional-independent-evidence-declaration-revision-desk",p104,8);bad105[k]=val;r105=enc(bad105);assert check105(r105,pin(r105),want104,p104)=="held_scope"
assert check105(want105,p105,want103,p103)=="held_scope"
print("PEACE R105: seven held, unresolved.")

v106=json.loads((here/"r106_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw106=(here/"r105_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw106)).encode()+b"\0"+raw106).hexdigest()==v106["parent_fixture_blob"]
assert v106["actual_people"]==0 and v106["actual_finance"] is v106["actual_approval"] is v106["empirical_peace_effect"] is None
def receipt106(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v106["parent_fixture_blob"],"approval":None}
want106=enc(receipt106("fictional-independent-evidence-declaration-revision-receipt-desk",p105,p104));p106=pin(want106)
def check106(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want106 and digest==p106 and check105(prior,prior_digest,want104,p104)=="held_unresolved_review" else "held_scope"
assert check106(want106,p106,want105,p105)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad106=receipt106("fictional-independent-evidence-declaration-revision-receipt-desk",p105,p104);bad106[k]=val;r106=enc(bad106);assert check106(r106,pin(r106),want105,p105)=="held_scope"
assert check106(want106,p106,want104,p104)=="held_scope"
print("PEACE R106: six held, unresolved.")

v107=json.loads((here/"r107_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw107=(here/"r106_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw107)).encode()+b"\0"+raw107).hexdigest()==v107["parent_fixture_blob"]
assert v107["actual_people"]==0 and v107["actual_finance"] is v107["actual_approval"] is v107["empirical_peace_effect"] is None
def evidence107(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v107["parent_fixture_blob"],"approval":None}
want107=enc(evidence107("fictional-independent-declaration-revision-receipt-evidence-desk",p106,p105));p107=pin(want107)
def check107(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want107 and digest==p107 and check106(prior,prior_digest,want105,p105)=="held_unresolved_review" else "held_scope"
assert check107(want107,p107,want106,p106)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad107=evidence107("fictional-independent-declaration-revision-receipt-evidence-desk",p106,p105);bad107[k]=val;r107=enc(bad107);assert check107(r107,pin(r107),want106,p106)=="held_scope"
assert check107(want107,p107,want105,p105)=="held_scope"
print("PEACE R107: six held, unresolved.")

v108=json.loads((here/"r108_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw108=(here/"r107_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw108)).encode()+b"\0"+raw108).hexdigest()==v108["parent_fixture_blob"]
assert v108["actual_people"]==0 and v108["actual_finance"] is v108["actual_approval"] is v108["empirical_peace_effect"] is None
def decl108(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v108["parent_fixture_blob"],"approval":None}
want108=enc(decl108("fictional-independent-receipt-evidence-declaration-desk",p107,p106));p108=pin(want108)
def check108(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want108 and digest==p108 and check107(prior,prior_digest,want106,p106)=="held_unresolved_review" else "held_scope"
assert check108(want108,p108,want107,p107)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad108=decl108("fictional-independent-receipt-evidence-declaration-desk",p107,p106);bad108[k]=val;r108=enc(bad108);assert check108(r108,pin(r108),want107,p107)=="held_scope"
assert check108(want108,p108,want106,p106)=="held_scope"
print("PEACE R108: six held, unresolved.")

v109=json.loads((here/"r109_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw109=(here/"r108_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw109)).encode()+b"\0"+raw109).hexdigest()==v109["parent_fixture_blob"]
assert v109["actual_people"]==0 and v109["actual_finance"] is v109["actual_approval"] is v109["empirical_peace_effect"] is None
def revision109(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v109["parent_fixture_blob"],"approval":None}
want109=enc(revision109("fictional-independent-evidence-declaration-revision-desk",p108,9));p109=pin(want109)
def check109(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want109 and digest==p109 and check108(prior,prior_digest,want107,p107)=="held_unresolved_review" else "held_scope"
assert check109(want109,p109,want108,p108)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",8),("revision",True),("source","wrong"),("approval",True)):
    bad109=revision109("fictional-independent-evidence-declaration-revision-desk",p108,9);bad109[k]=val;r109=enc(bad109);assert check109(r109,pin(r109),want108,p108)=="held_scope"
assert check109(want109,p109,want107,p107)=="held_scope"
print("PEACE R109: seven held, unresolved.")

v110=json.loads((here/"r110_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw110=(here/"r109_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw110)).encode()+b"\0"+raw110).hexdigest()==v110["parent_fixture_blob"]
assert v110["actual_people"]==0 and v110["actual_finance"] is v110["actual_approval"] is v110["empirical_peace_effect"] is None
def receipt110(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v110["parent_fixture_blob"],"approval":None}
want110=enc(receipt110("fictional-independent-evidence-declaration-revision-receipt-desk",p109,p108));p110=pin(want110)
def check110(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want110 and digest==p110 and check109(prior,prior_digest,want108,p108)=="held_unresolved_review" else "held_scope"
assert check110(want110,p110,want109,p109)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad110=receipt110("fictional-independent-evidence-declaration-revision-receipt-desk",p109,p108);bad110[k]=val;r110=enc(bad110);assert check110(r110,pin(r110),want109,p109)=="held_scope"
assert check110(want110,p110,want108,p108)=="held_scope"
print("PEACE R110: six held, unresolved.")

v111=json.loads((here/"r111_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw111=(here/"r110_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw111)).encode()+b"\0"+raw111).hexdigest()==v111["parent_fixture_blob"]
assert v111["actual_people"]==0 and v111["actual_finance"] is v111["actual_approval"] is v111["empirical_peace_effect"] is None
def evidence111(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v111["parent_fixture_blob"],"approval":None}
want111=enc(evidence111("fictional-independent-declaration-revision-receipt-evidence-desk",p110,p109));p111=pin(want111)
def check111(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want111 and digest==p111 and check110(prior,prior_digest,want109,p109)=="held_unresolved_review" else "held_scope"
assert check111(want111,p111,want110,p110)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad111=evidence111("fictional-independent-declaration-revision-receipt-evidence-desk",p110,p109);bad111[k]=val;r111=enc(bad111);assert check111(r111,pin(r111),want110,p110)=="held_scope"
assert check111(want111,p111,want109,p109)=="held_scope"
print("PEACE R111: six held, unresolved.")

v112=json.loads((here/"r112_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw112=(here/"r111_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw112)).encode()+b"\0"+raw112).hexdigest()==v112["parent_fixture_blob"]
assert v112["actual_people"]==0 and v112["actual_finance"] is v112["actual_approval"] is v112["empirical_peace_effect"] is None
def decl112(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v112["parent_fixture_blob"],"approval":None}
want112=enc(decl112("fictional-independent-receipt-evidence-declaration-desk",p111,p110));p112=pin(want112)
def check112(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want112 and digest==p112 and check111(prior,prior_digest,want110,p110)=="held_unresolved_review" else "held_scope"
assert check112(want112,p112,want111,p111)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad112=decl112("fictional-independent-receipt-evidence-declaration-desk",p111,p110);bad112[k]=val;r112=enc(bad112);assert check112(r112,pin(r112),want111,p111)=="held_scope"
assert check112(want112,p112,want110,p110)=="held_scope"
print("PEACE R112: six held, unresolved.")

v113=json.loads((here/"r113_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw113=(here/"r112_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw113)).encode()+b"\0"+raw113).hexdigest()==v113["parent_fixture_blob"]
assert v113["actual_people"]==0 and v113["actual_finance"] is v113["actual_approval"] is v113["empirical_peace_effect"] is None
def revision113(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v113["parent_fixture_blob"],"approval":None}
want113=enc(revision113("fictional-independent-evidence-declaration-revision-desk",p112,10));p113=pin(want113)
def check113(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want113 and digest==p113 and check112(prior,prior_digest,want111,p111)=="held_unresolved_review" else "held_scope"
assert check113(want113,p113,want112,p112)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",9),("revision",True),("source","wrong"),("approval",True)):
    bad113=revision113("fictional-independent-evidence-declaration-revision-desk",p112,10);bad113[k]=val;r113=enc(bad113);assert check113(r113,pin(r113),want112,p112)=="held_scope"
assert check113(want113,p113,want111,p111)=="held_scope"
print("PEACE R113: seven held, unresolved.")

v114=json.loads((here/"r114_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw114=(here/"r113_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw114)).encode()+b"\0"+raw114).hexdigest()==v114["parent_fixture_blob"]
assert v114["actual_people"]==0 and v114["actual_finance"] is v114["actual_approval"] is v114["empirical_peace_effect"] is None
def receipt114(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v114["parent_fixture_blob"],"approval":None}
want114=enc(receipt114("fictional-independent-evidence-declaration-revision-receipt-desk",p113,p112));p114=pin(want114)
def check114(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want114 and digest==p114 and check113(prior,prior_digest,want112,p112)=="held_unresolved_review" else "held_scope"
assert check114(want114,p114,want113,p113)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad114=receipt114("fictional-independent-evidence-declaration-revision-receipt-desk",p113,p112);bad114[k]=val;r114=enc(bad114);assert check114(r114,pin(r114),want113,p113)=="held_scope"
assert check114(want114,p114,want112,p112)=="held_scope"
print("PEACE R114: six held, unresolved.")

v115=json.loads((here/"r115_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw115=(here/"r114_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw115)).encode()+b"\0"+raw115).hexdigest()==v115["parent_fixture_blob"]
assert v115["actual_people"]==0 and v115["actual_finance"] is v115["actual_approval"] is v115["empirical_peace_effect"] is None
def evidence115(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v115["parent_fixture_blob"],"approval":None}
want115=enc(evidence115("fictional-independent-declaration-revision-receipt-evidence-desk",p114,p113));p115=pin(want115)
def check115(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want115 and digest==p115 and check114(prior,prior_digest,want113,p113)=="held_unresolved_review" else "held_scope"
assert check115(want115,p115,want114,p114)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad115=evidence115("fictional-independent-declaration-revision-receipt-evidence-desk",p114,p113);bad115[k]=val;r115=enc(bad115);assert check115(r115,pin(r115),want114,p114)=="held_scope"
assert check115(want115,p115,want113,p113)=="held_scope"
print("PEACE R115: six held, unresolved.")

v116=json.loads((here/"r116_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw116=(here/"r115_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw116)).encode()+b"\0"+raw116).hexdigest()==v116["parent_fixture_blob"]
assert v116["actual_people"]==0 and v116["actual_finance"] is v116["actual_approval"] is v116["empirical_peace_effect"] is None
def decl116(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v116["parent_fixture_blob"],"approval":None}
want116=enc(decl116("fictional-independent-receipt-evidence-declaration-desk",p115,p114));p116=pin(want116)
def check116(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want116 and digest==p116 and check115(prior,prior_digest,want114,p114)=="held_unresolved_review" else "held_scope"
assert check116(want116,p116,want115,p115)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad116=decl116("fictional-independent-receipt-evidence-declaration-desk",p115,p114);bad116[k]=val;r116=enc(bad116);assert check116(r116,pin(r116),want115,p115)=="held_scope"
assert check116(want116,p116,want114,p114)=="held_scope"
print("PEACE R116: six held, unresolved.")

v117=json.loads((here/"r117_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw117=(here/"r116_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw117)).encode()+b"\0"+raw117).hexdigest()==v117["parent_fixture_blob"]
assert v117["actual_people"]==0 and v117["actual_finance"] is v117["actual_approval"] is v117["empirical_peace_effect"] is None
def revision117(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v117["parent_fixture_blob"],"approval":None}
want117=enc(revision117("fictional-independent-evidence-declaration-revision-desk",p116,11));p117=pin(want117)
def check117(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want117 and digest==p117 and check116(prior,prior_digest,want115,p115)=="held_unresolved_review" else "held_scope"
assert check117(want117,p117,want116,p116)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",10),("revision",True),("source","wrong"),("approval",True)):
    bad117=revision117("fictional-independent-evidence-declaration-revision-desk",p116,11);bad117[k]=val;r117=enc(bad117);assert check117(r117,pin(r117),want116,p116)=="held_scope"
assert check117(want117,p117,want115,p115)=="held_scope"
print("PEACE R117: seven held, unresolved.")

v118=json.loads((here/"r118_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw118=(here/"r117_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw118)).encode()+b"\0"+raw118).hexdigest()==v118["parent_fixture_blob"]
assert v118["actual_people"]==0 and v118["actual_finance"] is v118["actual_approval"] is v118["empirical_peace_effect"] is None
def receipt118(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v118["parent_fixture_blob"],"approval":None}
want118=enc(receipt118("fictional-independent-evidence-declaration-revision-receipt-desk",p117,p116));p118=pin(want118)
def check118(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want118 and digest==p118 and check117(prior,prior_digest,want116,p116)=="held_unresolved_review" else "held_scope"
assert check118(want118,p118,want117,p117)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad118=receipt118("fictional-independent-evidence-declaration-revision-receipt-desk",p117,p116);bad118[k]=val;r118=enc(bad118);assert check118(r118,pin(r118),want117,p117)=="held_scope"
assert check118(want118,p118,want116,p116)=="held_scope"
print("PEACE R118: six held, unresolved.")

v119=json.loads((here/"r119_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw119=(here/"r118_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw119)).encode()+b"\0"+raw119).hexdigest()==v119["parent_fixture_blob"]
assert v119["actual_people"]==0 and v119["actual_finance"] is v119["actual_approval"] is v119["empirical_peace_effect"] is None
def evidence119(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v119["parent_fixture_blob"],"approval":None}
want119=enc(evidence119("fictional-independent-declaration-revision-receipt-evidence-desk",p118,p117));p119=pin(want119)
def check119(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want119 and digest==p119 and check118(prior,prior_digest,want117,p117)=="held_unresolved_review" else "held_scope"
assert check119(want119,p119,want118,p118)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad119=evidence119("fictional-independent-declaration-revision-receipt-evidence-desk",p118,p117);bad119[k]=val;r119=enc(bad119);assert check119(r119,pin(r119),want118,p118)=="held_scope"
assert check119(want119,p119,want117,p117)=="held_scope"
print("PEACE R119: six held, unresolved.")

v120=json.loads((here/"r120_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw120=(here/"r119_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw120)).encode()+b"\0"+raw120).hexdigest()==v120["parent_fixture_blob"]
assert v120["actual_people"]==0 and v120["actual_finance"] is v120["actual_approval"] is v120["empirical_peace_effect"] is None
def decl120(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v120["parent_fixture_blob"],"approval":None}
want120=enc(decl120("fictional-independent-receipt-evidence-declaration-desk",p119,p118));p120=pin(want120)
def check120(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want120 and digest==p120 and check119(prior,prior_digest,want118,p118)=="held_unresolved_review" else "held_scope"
assert check120(want120,p120,want119,p119)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad120=decl120("fictional-independent-receipt-evidence-declaration-desk",p119,p118);bad120[k]=val;r120=enc(bad120);assert check120(r120,pin(r120),want119,p119)=="held_scope"
assert check120(want120,p120,want118,p118)=="held_scope"
print("PEACE R120: six held, unresolved.")

v121=json.loads((here/"r121_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw121=(here/"r120_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw121)).encode()+b"\0"+raw121).hexdigest()==v121["parent_fixture_blob"]
assert v121["actual_people"]==0 and v121["actual_finance"] is v121["actual_approval"] is v121["empirical_peace_effect"] is None
def revision121(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v121["parent_fixture_blob"],"approval":None}
want121=enc(revision121("fictional-independent-evidence-declaration-revision-desk",p120,12));p121=pin(want121)
def check121(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want121 and digest==p121 and check120(prior,prior_digest,want119,p119)=="held_unresolved_review" else "held_scope"
assert check121(want121,p121,want120,p120)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",11),("revision",True),("source","wrong"),("approval",True)):
    bad121=revision121("fictional-independent-evidence-declaration-revision-desk",p120,12);bad121[k]=val;r121=enc(bad121);assert check121(r121,pin(r121),want120,p120)=="held_scope"
assert check121(want121,p121,want119,p119)=="held_scope"
print("PEACE R121: seven held, unresolved.")

v122=json.loads((here/"r122_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw122=(here/"r121_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw122)).encode()+b"\0"+raw122).hexdigest()==v122["parent_fixture_blob"]
assert v122["actual_people"]==0 and v122["actual_finance"] is v122["actual_approval"] is v122["empirical_peace_effect"] is None
def receipt122(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v122["parent_fixture_blob"],"approval":None}
want122=enc(receipt122("fictional-independent-evidence-declaration-revision-receipt-desk",p121,p120));p122=pin(want122)
def check122(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want122 and digest==p122 and check121(prior,prior_digest,want120,p120)=="held_unresolved_review" else "held_scope"
assert check122(want122,p122,want121,p121)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad122=receipt122("fictional-independent-evidence-declaration-revision-receipt-desk",p121,p120);bad122[k]=val;r122=enc(bad122);assert check122(r122,pin(r122),want121,p121)=="held_scope"
assert check122(want122,p122,want120,p120)=="held_scope"
print("PEACE R122: six held, unresolved.")

v123=json.loads((here/"r123_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw123=(here/"r122_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw123)).encode()+b"\0"+raw123).hexdigest()==v123["parent_fixture_blob"]
assert v123["actual_people"]==0 and v123["actual_finance"] is v123["actual_approval"] is v123["empirical_peace_effect"] is None
def evidence123(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v123["parent_fixture_blob"],"approval":None}
want123=enc(evidence123("fictional-independent-declaration-revision-receipt-evidence-desk",p122,p121));p123=pin(want123)
def check123(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want123 and digest==p123 and check122(prior,prior_digest,want121,p121)=="held_unresolved_review" else "held_scope"
assert check123(want123,p123,want122,p122)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad123=evidence123("fictional-independent-declaration-revision-receipt-evidence-desk",p122,p121);bad123[k]=val;r123=enc(bad123);assert check123(r123,pin(r123),want122,p122)=="held_scope"
assert check123(want123,p123,want121,p121)=="held_scope"
print("PEACE R123: six held, unresolved.")

v124=json.loads((here/"r124_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw124=(here/"r123_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw124)).encode()+b"\0"+raw124).hexdigest()==v124["parent_fixture_blob"]
assert v124["actual_people"]==0 and v124["actual_finance"] is v124["actual_approval"] is v124["empirical_peace_effect"] is None
def decl124(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v124["parent_fixture_blob"],"approval":None}
want124=enc(decl124("fictional-independent-receipt-evidence-declaration-desk",p123,p122));p124=pin(want124)
def check124(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want124 and digest==p124 and check123(prior,prior_digest,want122,p122)=="held_unresolved_review" else "held_scope"
assert check124(want124,p124,want123,p123)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad124=decl124("fictional-independent-receipt-evidence-declaration-desk",p123,p122);bad124[k]=val;r124=enc(bad124);assert check124(r124,pin(r124),want123,p123)=="held_scope"
assert check124(want124,p124,want122,p122)=="held_scope"
print("PEACE R124: six held, unresolved.")

v125=json.loads((here/"r125_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw125=(here/"r124_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw125)).encode()+b"\0"+raw125).hexdigest()==v125["parent_fixture_blob"]
assert v125["actual_people"]==0 and v125["actual_finance"] is v125["actual_approval"] is v125["empirical_peace_effect"] is None
def revision125(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v125["parent_fixture_blob"],"approval":None}
want125=enc(revision125("fictional-independent-evidence-declaration-revision-desk",p124,13));p125=pin(want125)
def check125(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want125 and digest==p125 and check124(prior,prior_digest,want123,p123)=="held_unresolved_review" else "held_scope"
assert check125(want125,p125,want124,p124)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",12),("revision",True),("source","wrong"),("approval",True)):
    bad125=revision125("fictional-independent-evidence-declaration-revision-desk",p124,13);bad125[k]=val;r125=enc(bad125);assert check125(r125,pin(r125),want124,p124)=="held_scope"
assert check125(want125,p125,want123,p123)=="held_scope"
print("PEACE R125: seven held, unresolved.")

v126=json.loads((here/"r126_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw126=(here/"r125_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw126)).encode()+b"\0"+raw126).hexdigest()==v126["parent_fixture_blob"]
assert v126["actual_people"]==0 and v126["actual_finance"] is v126["actual_approval"] is v126["empirical_peace_effect"] is None
def receipt126(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v126["parent_fixture_blob"],"approval":None}
want126=enc(receipt126("fictional-independent-evidence-declaration-revision-receipt-desk",p125,p124));p126=pin(want126)
def check126(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want126 and digest==p126 and check125(prior,prior_digest,want124,p124)=="held_unresolved_review" else "held_scope"
assert check126(want126,p126,want125,p125)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad126=receipt126("fictional-independent-evidence-declaration-revision-receipt-desk",p125,p124);bad126[k]=val;r126=enc(bad126);assert check126(r126,pin(r126),want125,p125)=="held_scope"
assert check126(want126,p126,want124,p124)=="held_scope"
print("PEACE R126: six held, unresolved.")

v127=json.loads((here/"r127_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw127=(here/"r126_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw127)).encode()+b"\0"+raw127).hexdigest()==v127["parent_fixture_blob"]
assert v127["actual_people"]==0 and v127["actual_finance"] is v127["actual_approval"] is v127["empirical_peace_effect"] is None
def evidence127(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v127["parent_fixture_blob"],"approval":None}
want127=enc(evidence127("fictional-independent-declaration-revision-receipt-evidence-desk",p126,p125));p127=pin(want127)
def check127(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want127 and digest==p127 and check126(prior,prior_digest,want125,p125)=="held_unresolved_review" else "held_scope"
assert check127(want127,p127,want126,p126)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad127=evidence127("fictional-independent-declaration-revision-receipt-evidence-desk",p126,p125);bad127[k]=val;r127=enc(bad127);assert check127(r127,pin(r127),want126,p126)=="held_scope"
assert check127(want127,p127,want125,p125)=="held_scope"
print("PEACE R127: six held, unresolved.")

v128=json.loads((here/"r128_receipt_evidence_decl.json").read_text(encoding="utf-8"))
raw128=(here/"r127_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw128)).encode()+b"\0"+raw128).hexdigest()==v128["parent_fixture_blob"]
assert v128["actual_people"]==0 and v128["actual_finance"] is v128["actual_approval"] is v128["empirical_peace_effect"] is None
def decl128(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v128["parent_fixture_blob"],"approval":None}
want128=enc(decl128("fictional-independent-receipt-evidence-declaration-desk",p127,p126));p128=pin(want128)
def check128(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want128 and digest==p128 and check127(prior,prior_digest,want126,p126)=="held_unresolved_review" else "held_scope"
assert check128(want128,p128,want127,p127)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad128=decl128("fictional-independent-receipt-evidence-declaration-desk",p127,p126);bad128[k]=val;r128=enc(bad128);assert check128(r128,pin(r128),want127,p127)=="held_scope"
assert check128(want128,p128,want126,p126)=="held_scope"
print("PEACE R128: six held, unresolved.")

v129=json.loads((here/"r129_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw129=(here/"r128_receipt_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw129)).encode()+b"\0"+raw129).hexdigest()==v129["parent_fixture_blob"]
assert v129["actual_people"]==0 and v129["actual_finance"] is v129["actual_approval"] is v129["empirical_peace_effect"] is None
def revision129(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v129["parent_fixture_blob"],"approval":None}
want129=enc(revision129("fictional-independent-evidence-declaration-revision-desk",p128,14));p129=pin(want129)
def check129(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want129 and digest==p129 and check128(prior,prior_digest,want127,p127)=="held_unresolved_review" else "held_scope"
assert check129(want129,p129,want128,p128)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",13),("revision",True),("source","wrong"),("approval",True)):
    bad129=revision129("fictional-independent-evidence-declaration-revision-desk",p128,14);bad129[k]=val;r129=enc(bad129);assert check129(r129,pin(r129),want128,p128)=="held_scope"
assert check129(want129,p129,want127,p127)=="held_scope"
print("PEACE R129: seven held, unresolved.")

v130=json.loads((here/"r130_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw130=(here/"r129_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw130)).encode()+b"\0"+raw130).hexdigest()==v130["parent_fixture_blob"]
assert v130["actual_people"]==0 and v130["actual_finance"] is v130["actual_approval"] is v130["empirical_peace_effect"] is None
def receipt130(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v130["parent_fixture_blob"],"approval":None}
want130=enc(receipt130("fictional-independent-evidence-declaration-revision-receipt-desk",p129,p128));p130=pin(want130)
def check130(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want130 and digest==p130 and check129(prior,prior_digest,want128,p128)=="held_unresolved_review" else "held_scope"
assert check130(want130,p130,want129,p129)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad130=receipt130("fictional-independent-evidence-declaration-revision-receipt-desk",p129,p128);bad130[k]=val;r130=enc(bad130);assert check130(r130,pin(r130),want129,p129)=="held_scope"
assert check130(want130,p130,want128,p128)=="held_scope"
print("PEACE R130: six held, unresolved.")

v131=json.loads((here/"r131_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw131=(here/"r130_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw131)).encode()+b"\0"+raw131).hexdigest()==v131["parent_fixture_blob"]
assert v131["actual_people"]==0 and v131["actual_finance"] is v131["actual_approval"] is v131["empirical_peace_effect"] is None
def evidence131(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v131["parent_fixture_blob"],"approval":None}
want131=enc(evidence131("fictional-independent-declaration-revision-receipt-evidence-desk",p130,p129));p131=pin(want131)
def check131(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want131 and digest==p131 and check130(prior,prior_digest,want129,p129)=="held_unresolved_review" else "held_scope"
assert check131(want131,p131,want130,p130)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad131=evidence131("fictional-independent-declaration-revision-receipt-evidence-desk",p130,p129);bad131[k]=val;r131=enc(bad131);assert check131(r131,pin(r131),want130,p130)=="held_scope"
assert check131(want131,p131,want129,p129)=="held_scope"
print("PEACE R131: six held, unresolved.")

v132=json.loads((here/"r132_evidence_decl.json").read_text(encoding="utf-8"))
raw132=(here/"r131_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw132)).encode()+b"\0"+raw132).hexdigest()==v132["parent_fixture_blob"]
assert v132["actual_people"]==0 and v132["actual_finance"] is v132["actual_approval"] is v132["empirical_peace_effect"] is None
def decl132(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v132["parent_fixture_blob"],"approval":None}
want132=enc(decl132("fictional-independent-receipt-evidence-declaration-desk",p131,p130));p132=pin(want132)
def check132(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want132 and digest==p132 and check131(prior,prior_digest,want130,p130)=="held_unresolved_review" else "held_scope"
assert check132(want132,p132,want131,p131)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad132=decl132("fictional-independent-receipt-evidence-declaration-desk",p131,p130);bad132[k]=val;r132=enc(bad132);assert check132(r132,pin(r132),want131,p131)=="held_scope"
assert check132(want132,p132,want130,p130)=="held_scope"
print("PEACE R132: six held, unresolved.")

v133=json.loads((here/"r133_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw133=(here/"r132_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw133)).encode()+b"\0"+raw133).hexdigest()==v133["parent_fixture_blob"]
assert v133["actual_people"]==0 and v133["actual_finance"] is v133["actual_approval"] is v133["empirical_peace_effect"] is None
def revision133(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v133["parent_fixture_blob"],"approval":None}
want133=enc(revision133("fictional-independent-evidence-declaration-revision-desk",p132,14));p133=pin(want133)
def check133(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want133 and digest==p133 and check132(prior,prior_digest,want131,p131)=="held_unresolved_review" else "held_scope"
assert check133(want133,p133,want132,p132)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",13),("revision",True),("source","wrong"),("approval",True)):
    bad133=revision133("fictional-independent-evidence-declaration-revision-desk",p132,14);bad133[k]=val;r133=enc(bad133);assert check133(r133,pin(r133),want132,p132)=="held_scope"
assert check133(want133,p133,want131,p131)=="held_scope"
print("PEACE R133: seven held, unresolved.")

v134=json.loads((here/"r134_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw134=(here/"r133_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw134)).encode()+b"\0"+raw134).hexdigest()==v134["parent_fixture_blob"]
assert v134["actual_people"]==0 and v134["actual_finance"] is v134["actual_approval"] is v134["empirical_peace_effect"] is None
def receipt134(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v134["parent_fixture_blob"],"approval":None}
want134=enc(receipt134("fictional-independent-evidence-declaration-revision-receipt-desk",p133,p132));p134=pin(want134)
def check134(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want134 and digest==p134 and check133(prior,prior_digest,want132,p132)=="held_unresolved_review" else "held_scope"
assert check134(want134,p134,want133,p133)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad134=receipt134("fictional-independent-evidence-declaration-revision-receipt-desk",p133,p132);bad134[k]=val;r134=enc(bad134);assert check134(r134,pin(r134),want133,p133)=="held_scope"
assert check134(want134,p134,want132,p132)=="held_scope"
print("PEACE R134: six held, unresolved.")

v135=json.loads((here/"r135_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw135=(here/"r134_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw135)).encode()+b"\0"+raw135).hexdigest()==v135["parent_fixture_blob"]
assert v135["actual_people"]==0 and v135["actual_finance"] is v135["actual_approval"] is v135["empirical_peace_effect"] is None
def evidence135(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v135["parent_fixture_blob"],"approval":None}
want135=enc(evidence135("fictional-independent-declaration-revision-receipt-evidence-desk",p134,p133));p135=pin(want135)
def check135(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want135 and digest==p135 and check134(prior,prior_digest,want133,p133)=="held_unresolved_review" else "held_scope"
assert check135(want135,p135,want134,p134)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad135=evidence135("fictional-independent-declaration-revision-receipt-evidence-desk",p134,p133);bad135[k]=val;r135=enc(bad135);assert check135(r135,pin(r135),want134,p134)=="held_scope"
assert check135(want135,p135,want133,p133)=="held_scope"
print("PEACE R135: six held, unresolved.")

v136=json.loads((here/"r136_evidence_decl.json").read_text(encoding="utf-8"))
raw136=(here/"r135_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw136)).encode()+b"\0"+raw136).hexdigest()==v136["parent_fixture_blob"]
assert v136["actual_people"]==0 and v136["actual_finance"] is v136["actual_approval"] is v136["empirical_peace_effect"] is None
def decl136(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v136["parent_fixture_blob"],"approval":None}
want136=enc(decl136("fictional-independent-receipt-evidence-declaration-desk",p135,p134));p136=pin(want136)
def check136(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want136 and digest==p136 and check135(prior,prior_digest,want134,p134)=="held_unresolved_review" else "held_scope"
assert check136(want136,p136,want135,p135)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad136=decl136("fictional-independent-receipt-evidence-declaration-desk",p135,p134);bad136[k]=val;r136=enc(bad136);assert check136(r136,pin(r136),want135,p135)=="held_scope"
assert check136(want136,p136,want134,p134)=="held_scope"
print("PEACE R136: six held, unresolved.")

v137=json.loads((here/"r137_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw137=(here/"r136_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw137)).encode()+b"\0"+raw137).hexdigest()==v137["parent_fixture_blob"]
assert v137["actual_people"]==0 and v137["actual_finance"] is v137["actual_approval"] is v137["empirical_peace_effect"] is None
def revision137(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v137["parent_fixture_blob"],"approval":None}
want137=enc(revision137("fictional-independent-evidence-declaration-revision-desk",p136,14));p137=pin(want137)
def check137(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want137 and digest==p137 and check136(prior,prior_digest,want135,p135)=="held_unresolved_review" else "held_scope"
assert check137(want137,p137,want136,p136)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",13),("revision",True),("source","wrong"),("approval",True)):
    bad137=revision137("fictional-independent-evidence-declaration-revision-desk",p136,14);bad137[k]=val;r137=enc(bad137);assert check137(r137,pin(r137),want136,p136)=="held_scope"
assert check137(want137,p137,want135,p135)=="held_scope"
print("PEACE R137: seven held, unresolved.")

v138=json.loads((here/"r138_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw138=(here/"r137_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw138)).encode()+b"\0"+raw138).hexdigest()==v138["parent_fixture_blob"]
assert v138["actual_people"]==0 and v138["actual_finance"] is v138["actual_approval"] is v138["empirical_peace_effect"] is None
def receipt138(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v138["parent_fixture_blob"],"approval":None}
want138=enc(receipt138("fictional-independent-evidence-declaration-revision-receipt-desk",p137,p136));p138=pin(want138)
def check138(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want138 and digest==p138 and check137(prior,prior_digest,want136,p136)=="held_unresolved_review" else "held_scope"
assert check138(want138,p138,want137,p137)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad138=receipt138("fictional-independent-evidence-declaration-revision-receipt-desk",p137,p136);bad138[k]=val;r138=enc(bad138);assert check138(r138,pin(r138),want137,p137)=="held_scope"
assert check138(want138,p138,want136,p136)=="held_scope"
print("PEACE R138: six held, unresolved.")

v139=json.loads((here/"r139_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw139=(here/"r138_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw139)).encode()+b"\0"+raw139).hexdigest()==v139["parent_fixture_blob"]
assert v139["actual_people"]==0 and v139["actual_finance"] is v139["actual_approval"] is v139["empirical_peace_effect"] is None
def evidence139(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v139["parent_fixture_blob"],"approval":None}
want139=enc(evidence139("fictional-independent-declaration-revision-receipt-evidence-desk",p138,p137));p139=pin(want139)
def check139(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want139 and digest==p139 and check138(prior,prior_digest,want137,p137)=="held_unresolved_review" else "held_scope"
assert check139(want139,p139,want138,p138)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad139=evidence139("fictional-independent-declaration-revision-receipt-evidence-desk",p138,p137);bad139[k]=val;r139=enc(bad139);assert check139(r139,pin(r139),want138,p138)=="held_scope"
assert check139(want139,p139,want137,p137)=="held_scope"
print("PEACE R139: six held, unresolved.")

v140=json.loads((here/"r140_evidence_decl.json").read_text(encoding="utf-8"))
raw140=(here/"r139_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw140)).encode()+b"\0"+raw140).hexdigest()==v140["parent_fixture_blob"]
assert v140["actual_people"]==0 and v140["actual_finance"] is v140["actual_approval"] is v140["empirical_peace_effect"] is None
def decl140(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v140["parent_fixture_blob"],"approval":None}
want140=enc(decl140("fictional-independent-receipt-evidence-declaration-desk",p139,p138));p140=pin(want140)
def check140(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want140 and digest==p140 and check139(prior,prior_digest,want138,p138)=="held_unresolved_review" else "held_scope"
assert check140(want140,p140,want139,p139)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad140=decl140("fictional-independent-receipt-evidence-declaration-desk",p139,p138);bad140[k]=val;r140=enc(bad140);assert check140(r140,pin(r140),want139,p139)=="held_scope"
assert check140(want140,p140,want138,p138)=="held_scope"
print("PEACE R140: six held, unresolved.")

v141=json.loads((here/"r141_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw141=(here/"r140_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw141)).encode()+b"\0"+raw141).hexdigest()==v141["parent_fixture_blob"]
assert v141["actual_people"]==0 and v141["actual_finance"] is v141["actual_approval"] is v141["empirical_peace_effect"] is None
def revision141(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v141["parent_fixture_blob"],"approval":None}
want141=enc(revision141("fictional-independent-evidence-declaration-revision-desk",p140,14));p141=pin(want141)
def check141(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want141 and digest==p141 and check140(prior,prior_digest,want139,p139)=="held_unresolved_review" else "held_scope"
assert check141(want141,p141,want140,p140)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",13),("revision",True),("source","wrong"),("approval",True)):
    bad141=revision141("fictional-independent-evidence-declaration-revision-desk",p140,14);bad141[k]=val;r141=enc(bad141);assert check141(r141,pin(r141),want140,p140)=="held_scope"
assert check141(want141,p141,want139,p139)=="held_scope"
print("PEACE R141: seven held, unresolved.")

v142=json.loads((here/"r142_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw142=(here/"r141_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw142)).encode()+b"\0"+raw142).hexdigest()==v142["parent_fixture_blob"]
assert v142["actual_people"]==0 and v142["actual_finance"] is v142["actual_approval"] is v142["empirical_peace_effect"] is None
def receipt142(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v142["parent_fixture_blob"],"approval":None}
want142=enc(receipt142("fictional-independent-evidence-declaration-revision-receipt-desk",p141,p140));p142=pin(want142)
def check142(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want142 and digest==p142 and check141(prior,prior_digest,want140,p140)=="held_unresolved_review" else "held_scope"
assert check142(want142,p142,want141,p141)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad142=receipt142("fictional-independent-evidence-declaration-revision-receipt-desk",p141,p140);bad142[k]=val;r142=enc(bad142);assert check142(r142,pin(r142),want141,p141)=="held_scope"
assert check142(want142,p142,want140,p140)=="held_scope"
print("PEACE R142: six held, unresolved.")

v143=json.loads((here/"r143_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw143=(here/"r142_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw143)).encode()+b"\0"+raw143).hexdigest()==v143["parent_fixture_blob"]
assert v143["actual_people"]==0 and v143["actual_finance"] is v143["actual_approval"] is v143["empirical_peace_effect"] is None
def evidence143(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v143["parent_fixture_blob"],"approval":None}
want143=enc(evidence143("fictional-independent-declaration-revision-receipt-evidence-desk",p142,p141));p143=pin(want143)
def check143(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want143 and digest==p143 and check142(prior,prior_digest,want141,p141)=="held_unresolved_review" else "held_scope"
assert check143(want143,p143,want142,p142)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad143=evidence143("fictional-independent-declaration-revision-receipt-evidence-desk",p142,p141);bad143[k]=val;r143=enc(bad143);assert check143(r143,pin(r143),want142,p142)=="held_scope"
assert check143(want143,p143,want141,p141)=="held_scope"
print("PEACE R143: six held, unresolved.")

v144=json.loads((here/"r144_evidence_decl.json").read_text(encoding="utf-8"))
raw144=(here/"r143_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw144)).encode()+b"\0"+raw144).hexdigest()==v144["parent_fixture_blob"]
assert v144["actual_people"]==0 and v144["actual_finance"] is v144["actual_approval"] is v144["empirical_peace_effect"] is None
def decl144(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v144["parent_fixture_blob"],"approval":None}
want144=enc(decl144("fictional-independent-receipt-evidence-declaration-desk",p143,p142));p144=pin(want144)
def check144(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want144 and digest==p144 and check143(prior,prior_digest,want142,p142)=="held_unresolved_review" else "held_scope"
assert check144(want144,p144,want143,p143)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad144=decl144("fictional-independent-receipt-evidence-declaration-desk",p143,p142);bad144[k]=val;r144=enc(bad144);assert check144(r144,pin(r144),want143,p143)=="held_scope"
assert check144(want144,p144,want142,p142)=="held_scope"
print("PEACE R144: six held, unresolved.")

v145=json.loads((here/"r145_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw145=(here/"r144_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw145)).encode()+b"\0"+raw145).hexdigest()==v145["parent_fixture_blob"]
assert v145["actual_people"]==0 and v145["actual_finance"] is v145["actual_approval"] is v145["empirical_peace_effect"] is None
def revision145(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v145["parent_fixture_blob"],"approval":None}
want145=enc(revision145("fictional-independent-evidence-declaration-revision-desk",p144,14));p145=pin(want145)
def check145(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want145 and digest==p145 and check144(prior,prior_digest,want143,p143)=="held_unresolved_review" else "held_scope"
assert check145(want145,p145,want144,p144)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",13),("revision",True),("source","wrong"),("approval",True)):
    bad145=revision145("fictional-independent-evidence-declaration-revision-desk",p144,14);bad145[k]=val;r145=enc(bad145);assert check145(r145,pin(r145),want144,p144)=="held_scope"
assert check145(want145,p145,want143,p143)=="held_scope"
print("PEACE R145: seven held, unresolved.")

v146=json.loads((here/"r146_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw146=(here/"r145_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw146)).encode()+b"\0"+raw146).hexdigest()==v146["parent_fixture_blob"]
assert v146["actual_people"]==0 and v146["actual_finance"] is v146["actual_approval"] is v146["empirical_peace_effect"] is None
def receipt146(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v146["parent_fixture_blob"],"approval":None}
want146=enc(receipt146("fictional-independent-evidence-declaration-revision-receipt-desk",p145,p144));p146=pin(want146)
def check146(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want146 and digest==p146 and check145(prior,prior_digest,want144,p144)=="held_unresolved_review" else "held_scope"
assert check146(want146,p146,want145,p145)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad146=receipt146("fictional-independent-evidence-declaration-revision-receipt-desk",p145,p144);bad146[k]=val;r146=enc(bad146);assert check146(r146,pin(r146),want145,p145)=="held_scope"
assert check146(want146,p146,want144,p144)=="held_scope"
print("PEACE R146: six held, unresolved.")

v147=json.loads((here/"r147_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw147=(here/"r146_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw147)).encode()+b"\0"+raw147).hexdigest()==v147["parent_fixture_blob"]
assert v147["actual_people"]==0 and v147["actual_finance"] is v147["actual_approval"] is v147["empirical_peace_effect"] is None
def evidence147(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v147["parent_fixture_blob"],"approval":None}
want147=enc(evidence147("fictional-independent-declaration-revision-receipt-evidence-desk",p146,p145));p147=pin(want147)
def check147(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want147 and digest==p147 and check146(prior,prior_digest,want145,p145)=="held_unresolved_review" else "held_scope"
assert check147(want147,p147,want146,p146)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad147=evidence147("fictional-independent-declaration-revision-receipt-evidence-desk",p146,p145);bad147[k]=val;r147=enc(bad147);assert check147(r147,pin(r147),want146,p146)=="held_scope"
assert check147(want147,p147,want145,p145)=="held_scope"
print("PEACE R147: six held, unresolved.")

v148=json.loads((here/"r148_evidence_decl.json").read_text(encoding="utf-8"))
raw148=(here/"r147_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw148)).encode()+b"\0"+raw148).hexdigest()==v148["parent_fixture_blob"]
assert v148["actual_people"]==0 and v148["actual_finance"] is v148["actual_approval"] is v148["empirical_peace_effect"] is None
def decl148(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v148["parent_fixture_blob"],"approval":None}
want148=enc(decl148("fictional-independent-receipt-evidence-declaration-desk",p147,p146));p148=pin(want148)
def check148(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want148 and digest==p148 and check147(prior,prior_digest,want146,p146)=="held_unresolved_review" else "held_scope"
assert check148(want148,p148,want147,p147)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad148=decl148("fictional-independent-receipt-evidence-declaration-desk",p147,p146);bad148[k]=val;r148=enc(bad148);assert check148(r148,pin(r148),want147,p147)=="held_scope"
assert check148(want148,p148,want146,p146)=="held_scope"
print("PEACE R148: six held, unresolved.")

v149=json.loads((here/"r149_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw149=(here/"r148_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw149)).encode()+b"\0"+raw149).hexdigest()==v149["parent_fixture_blob"]
assert v149["actual_people"]==0 and v149["actual_finance"] is v149["actual_approval"] is v149["empirical_peace_effect"] is None
def revision149(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v149["parent_fixture_blob"],"approval":None}
want149=enc(revision149("fictional-independent-evidence-declaration-revision-desk",p148,14));p149=pin(want149)
def check149(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want149 and digest==p149 and check148(prior,prior_digest,want147,p147)=="held_unresolved_review" else "held_scope"
assert check149(want149,p149,want148,p148)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",13),("revision",True),("source","wrong"),("approval",True)):
    bad149=revision149("fictional-independent-evidence-declaration-revision-desk",p148,14);bad149[k]=val;r149=enc(bad149);assert check149(r149,pin(r149),want148,p148)=="held_scope"
assert check149(want149,p149,want147,p147)=="held_scope"
print("PEACE R149: seven held, unresolved.")

v150=json.loads((here/"r150_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw150=(here/"r149_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw150)).encode()+b"\0"+raw150).hexdigest()==v150["parent_fixture_blob"]
assert v150["actual_people"]==0 and v150["actual_finance"] is v150["actual_approval"] is v150["empirical_peace_effect"] is None
def receipt150(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v150["parent_fixture_blob"],"approval":None}
want150=enc(receipt150("fictional-independent-evidence-declaration-revision-receipt-desk",p149,p148));p150=pin(want150)
def check150(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want150 and digest==p150 and check149(prior,prior_digest,want148,p148)=="held_unresolved_review" else "held_scope"
assert check150(want150,p150,want149,p149)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad150=receipt150("fictional-independent-evidence-declaration-revision-receipt-desk",p149,p148);bad150[k]=val;r150=enc(bad150);assert check150(r150,pin(r150),want149,p149)=="held_scope"
assert check150(want150,p150,want148,p148)=="held_scope"
print("PEACE R150: six held, unresolved.")

v151=json.loads((here/"r151_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw151=(here/"r150_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw151)).encode()+b"\0"+raw151).hexdigest()==v151["parent_fixture_blob"]
assert v151["actual_people"]==0 and v151["actual_finance"] is v151["actual_approval"] is v151["empirical_peace_effect"] is None
def evidence151(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v151["parent_fixture_blob"],"approval":None}
want151=enc(evidence151("fictional-independent-declaration-revision-receipt-evidence-desk",p150,p149));p151=pin(want151)
def check151(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want151 and digest==p151 and check150(prior,prior_digest,want149,p149)=="held_unresolved_review" else "held_scope"
assert check151(want151,p151,want150,p150)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad151=evidence151("fictional-independent-declaration-revision-receipt-evidence-desk",p150,p149);bad151[k]=val;r151=enc(bad151);assert check151(r151,pin(r151),want150,p150)=="held_scope"
assert check151(want151,p151,want149,p149)=="held_scope"
print("PEACE R151: six held, unresolved.")

v152=json.loads((here/"r152_evidence_decl.json").read_text(encoding="utf-8"))
raw152=(here/"r151_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw152)).encode()+b"\0"+raw152).hexdigest()==v152["parent_fixture_blob"]
assert v152["actual_people"]==0 and v152["actual_finance"] is v152["actual_approval"] is v152["empirical_peace_effect"] is None
def decl152(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v152["parent_fixture_blob"],"approval":None}
want152=enc(decl152("fictional-independent-receipt-evidence-declaration-desk",p151,p150));p152=pin(want152)
def check152(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want152 and digest==p152 and check151(prior,prior_digest,want150,p150)=="held_unresolved_review" else "held_scope"
assert check152(want152,p152,want151,p151)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad152=decl152("fictional-independent-receipt-evidence-declaration-desk",p151,p150);bad152[k]=val;r152=enc(bad152);assert check152(r152,pin(r152),want151,p151)=="held_scope"
assert check152(want152,p152,want150,p150)=="held_scope"
print("PEACE R152: six held, unresolved.")

v153=json.loads((here/"r153_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw153=(here/"r152_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw153)).encode()+b"\0"+raw153).hexdigest()==v153["parent_fixture_blob"]
assert v153["actual_people"]==0 and v153["actual_finance"] is v153["actual_approval"] is v153["empirical_peace_effect"] is None
def revision153(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v153["parent_fixture_blob"],"approval":None}
want153=enc(revision153("fictional-independent-evidence-declaration-revision-desk",p152,14));p153=pin(want153)
def check153(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want153 and digest==p153 and check152(prior,prior_digest,want151,p151)=="held_unresolved_review" else "held_scope"
assert check153(want153,p153,want152,p152)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",13),("revision",True),("source","wrong"),("approval",True)):
    bad153=revision153("fictional-independent-evidence-declaration-revision-desk",p152,14);bad153[k]=val;r153=enc(bad153);assert check153(r153,pin(r153),want152,p152)=="held_scope"
assert check153(want153,p153,want151,p151)=="held_scope"
print("PEACE R153: seven held, unresolved.")

v154=json.loads((here/"r154_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw154=(here/"r153_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw154)).encode()+b"\0"+raw154).hexdigest()==v154["parent_fixture_blob"]
assert v154["actual_people"]==0 and v154["actual_finance"] is v154["actual_approval"] is v154["empirical_peace_effect"] is None
def receipt154(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v154["parent_fixture_blob"],"approval":None}
want154=enc(receipt154("fictional-independent-evidence-declaration-revision-receipt-desk",p153,p152));p154=pin(want154)
def check154(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want154 and digest==p154 and check153(prior,prior_digest,want152,p152)=="held_unresolved_review" else "held_scope"
assert check154(want154,p154,want153,p153)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad154=receipt154("fictional-independent-evidence-declaration-revision-receipt-desk",p153,p152);bad154[k]=val;r154=enc(bad154);assert check154(r154,pin(r154),want153,p153)=="held_scope"
assert check154(want154,p154,want152,p152)=="held_scope"
print("PEACE R154: six held, unresolved.")

v155=json.loads((here/"r155_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw155=(here/"r154_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw155)).encode()+b"\0"+raw155).hexdigest()==v155["parent_fixture_blob"]
assert v155["actual_people"]==0 and v155["actual_finance"] is v155["actual_approval"] is v155["empirical_peace_effect"] is None
def evidence155(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v155["parent_fixture_blob"],"approval":None}
want155=enc(evidence155("fictional-independent-declaration-revision-receipt-evidence-desk",p154,p153));p155=pin(want155)
def check155(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want155 and digest==p155 and check154(prior,prior_digest,want153,p153)=="held_unresolved_review" else "held_scope"
assert check155(want155,p155,want154,p154)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad155=evidence155("fictional-independent-declaration-revision-receipt-evidence-desk",p154,p153);bad155[k]=val;r155=enc(bad155);assert check155(r155,pin(r155),want154,p154)=="held_scope"
assert check155(want155,p155,want153,p153)=="held_scope"
print("PEACE R155: six held, unresolved.")

v156=json.loads((here/"r156_evidence_decl.json").read_text(encoding="utf-8"))
raw156=(here/"r155_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw156)).encode()+b"\0"+raw156).hexdigest()==v156["parent_fixture_blob"]
assert v156["actual_people"]==0 and v156["actual_finance"] is v156["actual_approval"] is v156["empirical_peace_effect"] is None
def decl156(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v156["parent_fixture_blob"],"approval":None}
want156=enc(decl156("fictional-independent-receipt-evidence-declaration-desk",p155,p154));p156=pin(want156)
def check156(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want156 and digest==p156 and check155(prior,prior_digest,want154,p154)=="held_unresolved_review" else "held_scope"
assert check156(want156,p156,want155,p155)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad156=decl156("fictional-independent-receipt-evidence-declaration-desk",p155,p154);bad156[k]=val;r156=enc(bad156);assert check156(r156,pin(r156),want155,p155)=="held_scope"
assert check156(want156,p156,want154,p154)=="held_scope"
print("PEACE R156: six held, unresolved.")

v157=json.loads((here/"r157_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw157=(here/"r156_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw157)).encode()+b"\0"+raw157).hexdigest()==v157["parent_fixture_blob"]
assert v157["actual_people"]==0 and v157["actual_finance"] is v157["actual_approval"] is v157["empirical_peace_effect"] is None
def revision157(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v157["parent_fixture_blob"],"approval":None}
want157=enc(revision157("fictional-independent-evidence-declaration-revision-desk",p156,15));p157=pin(want157)
def check157(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want157 and digest==p157 and check156(prior,prior_digest,want155,p155)=="held_unresolved_review" else "held_scope"
assert check157(want157,p157,want156,p156)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",14),("revision",True),("source","wrong"),("approval",True)):
    bad157=revision157("fictional-independent-evidence-declaration-revision-desk",p156,15);bad157[k]=val;r157=enc(bad157);assert check157(r157,pin(r157),want156,p156)=="held_scope"
assert check157(want157,p157,want155,p155)=="held_scope"
print("PEACE R157: seven held, unresolved.")

v158=json.loads((here/"r158_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw158=(here/"r157_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw158)).encode()+b"\0"+raw158).hexdigest()==v158["parent_fixture_blob"]
assert v158["actual_people"]==0 and v158["actual_finance"] is v158["actual_approval"] is v158["empirical_peace_effect"] is None
def receipt158(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v158["parent_fixture_blob"],"approval":None}
want158=enc(receipt158("fictional-independent-evidence-declaration-revision-receipt-desk",p157,p156));p158=pin(want158)
def check158(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want158 and digest==p158 and check157(prior,prior_digest,want156,p156)=="held_unresolved_review" else "held_scope"
assert check158(want158,p158,want157,p157)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad158=receipt158("fictional-independent-evidence-declaration-revision-receipt-desk",p157,p156);bad158[k]=val;r158=enc(bad158);assert check158(r158,pin(r158),want157,p157)=="held_scope"
assert check158(want158,p158,want156,p156)=="held_scope"
print("PEACE R158: six held, unresolved.")

v159=json.loads((here/"r159_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw159=(here/"r158_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw159)).encode()+b"\0"+raw159).hexdigest()==v159["parent_fixture_blob"]
assert v159["actual_people"]==0 and v159["actual_finance"] is v159["actual_approval"] is v159["empirical_peace_effect"] is None
def evidence159(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v159["parent_fixture_blob"],"approval":None}
want159=enc(evidence159("fictional-independent-declaration-revision-receipt-evidence-desk",p158,p157));p159=pin(want159)
def check159(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want159 and digest==p159 and check158(prior,prior_digest,want157,p157)=="held_unresolved_review" else "held_scope"
assert check159(want159,p159,want158,p158)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad159=evidence159("fictional-independent-declaration-revision-receipt-evidence-desk",p158,p157);bad159[k]=val;r159=enc(bad159);assert check159(r159,pin(r159),want158,p158)=="held_scope"
assert check159(want159,p159,want157,p157)=="held_scope"
print("PEACE R159: six held, unresolved.")

v160=json.loads((here/"r160_evidence_decl.json").read_text(encoding="utf-8"))
raw160=(here/"r159_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw160)).encode()+b"\0"+raw160).hexdigest()==v160["parent_fixture_blob"]
assert v160["actual_people"]==0 and v160["actual_finance"] is v160["actual_approval"] is v160["empirical_peace_effect"] is None
def decl160(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v160["parent_fixture_blob"],"approval":None}
want160=enc(decl160("fictional-independent-receipt-evidence-declaration-desk",p159,p158));p160=pin(want160)
def check160(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want160 and digest==p160 and check159(prior,prior_digest,want158,p158)=="held_unresolved_review" else "held_scope"
assert check160(want160,p160,want159,p159)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad160=decl160("fictional-independent-receipt-evidence-declaration-desk",p159,p158);bad160[k]=val;r160=enc(bad160);assert check160(r160,pin(r160),want159,p159)=="held_scope"
assert check160(want160,p160,want158,p158)=="held_scope"
print("PEACE R160: six held, unresolved.")

v161=json.loads((here/"r161_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw161=(here/"r160_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw161)).encode()+b"\0"+raw161).hexdigest()==v161["parent_fixture_blob"]
assert v161["actual_people"]==0 and v161["actual_finance"] is v161["actual_approval"] is v161["empirical_peace_effect"] is None
def revision161(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v161["parent_fixture_blob"],"approval":None}
want161=enc(revision161("fictional-independent-evidence-declaration-revision-desk",p160,16));p161=pin(want161)
def check161(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want161 and digest==p161 and check160(prior,prior_digest,want159,p159)=="held_unresolved_review" else "held_scope"
assert check161(want161,p161,want160,p160)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",15),("revision",True),("source","wrong"),("approval",True)):
    bad161=revision161("fictional-independent-evidence-declaration-revision-desk",p160,16);bad161[k]=val;r161=enc(bad161);assert check161(r161,pin(r161),want160,p160)=="held_scope"
assert check161(want161,p161,want159,p159)=="held_scope"
print("PEACE R161: seven held, unresolved.")

v162=json.loads((here/"r162_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw162=(here/"r161_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw162)).encode()+b"\0"+raw162).hexdigest()==v162["parent_fixture_blob"]
assert v162["actual_people"]==0 and v162["actual_finance"] is v162["actual_approval"] is v162["empirical_peace_effect"] is None
def receipt162(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v162["parent_fixture_blob"],"approval":None}
want162=enc(receipt162("fictional-independent-evidence-declaration-revision-receipt-desk",p161,p160));p162=pin(want162)
def check162(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want162 and digest==p162 and check161(prior,prior_digest,want160,p160)=="held_unresolved_review" else "held_scope"
assert check162(want162,p162,want161,p161)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad162=receipt162("fictional-independent-evidence-declaration-revision-receipt-desk",p161,p160);bad162[k]=val;r162=enc(bad162);assert check162(r162,pin(r162),want161,p161)=="held_scope"
assert check162(want162,p162,want160,p160)=="held_scope"
print("PEACE R162: six held, unresolved.")

v163=json.loads((here/"r163_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw163=(here/"r162_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw163)).encode()+b"\0"+raw163).hexdigest()==v163["parent_fixture_blob"]
assert v163["actual_people"]==0 and v163["actual_finance"] is v163["actual_approval"] is v163["empirical_peace_effect"] is None
def evidence163(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v163["parent_fixture_blob"],"approval":None}
want163=enc(evidence163("fictional-independent-declaration-revision-receipt-evidence-desk",p162,p161));p163=pin(want163)
def check163(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want163 and digest==p163 and check162(prior,prior_digest,want161,p161)=="held_unresolved_review" else "held_scope"
assert check163(want163,p163,want162,p162)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad163=evidence163("fictional-independent-declaration-revision-receipt-evidence-desk",p162,p161);bad163[k]=val;r163=enc(bad163);assert check163(r163,pin(r163),want162,p162)=="held_scope"
assert check163(want163,p163,want161,p161)=="held_scope"
print("PEACE R163: six held, unresolved.")

v164=json.loads((here/"r164_evidence_decl.json").read_text(encoding="utf-8"))
raw164=(here/"r163_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw164)).encode()+b"\0"+raw164).hexdigest()==v164["parent_fixture_blob"]
assert v164["actual_people"]==0 and v164["actual_finance"] is v164["actual_approval"] is v164["empirical_peace_effect"] is None
def decl164(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v164["parent_fixture_blob"],"approval":None}
want164=enc(decl164("fictional-independent-receipt-evidence-declaration-desk",p163,p162));p164=pin(want164)
def check164(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want164 and digest==p164 and check163(prior,prior_digest,want162,p162)=="held_unresolved_review" else "held_scope"
assert check164(want164,p164,want163,p163)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad164=decl164("fictional-independent-receipt-evidence-declaration-desk",p163,p162);bad164[k]=val;r164=enc(bad164);assert check164(r164,pin(r164),want163,p163)=="held_scope"
assert check164(want164,p164,want162,p162)=="held_scope"
print("PEACE R164: six held, unresolved.")

v165=json.loads((here/"r165_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw165=(here/"r164_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw165)).encode()+b"\0"+raw165).hexdigest()==v165["parent_fixture_blob"]
assert v165["actual_people"]==0 and v165["actual_finance"] is v165["actual_approval"] is v165["empirical_peace_effect"] is None
def revision165(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v165["parent_fixture_blob"],"approval":None}
want165=enc(revision165("fictional-independent-evidence-declaration-revision-desk",p164,17));p165=pin(want165)
def check165(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want165 and digest==p165 and check164(prior,prior_digest,want163,p163)=="held_unresolved_review" else "held_scope"
assert check165(want165,p165,want164,p164)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",16),("revision",True),("source","wrong"),("approval",True)):
    bad165=revision165("fictional-independent-evidence-declaration-revision-desk",p164,17);bad165[k]=val;r165=enc(bad165);assert check165(r165,pin(r165),want164,p164)=="held_scope"
assert check165(want165,p165,want163,p163)=="held_scope"
print("PEACE R165: seven held, unresolved.")

v166=json.loads((here/"r166_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw166=(here/"r165_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw166)).encode()+b"\0"+raw166).hexdigest()==v166["parent_fixture_blob"]
assert v166["actual_people"]==0 and v166["actual_finance"] is v166["actual_approval"] is v166["empirical_peace_effect"] is None
def receipt166(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v166["parent_fixture_blob"],"approval":None}
want166=enc(receipt166("fictional-independent-evidence-declaration-revision-receipt-desk",p165,p164));p166=pin(want166)
def check166(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want166 and digest==p166 and check165(prior,prior_digest,want164,p164)=="held_unresolved_review" else "held_scope"
assert check166(want166,p166,want165,p165)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad166=receipt166("fictional-independent-evidence-declaration-revision-receipt-desk",p165,p164);bad166[k]=val;r166=enc(bad166);assert check166(r166,pin(r166),want165,p165)=="held_scope"
assert check166(want166,p166,want164,p164)=="held_scope"
print("PEACE R166: six held, unresolved.")

v167=json.loads((here/"r167_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw167=(here/"r166_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw167)).encode()+b"\0"+raw167).hexdigest()==v167["parent_fixture_blob"]
assert v167["actual_people"]==0 and v167["actual_finance"] is v167["actual_approval"] is v167["empirical_peace_effect"] is None
def evidence167(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v167["parent_fixture_blob"],"approval":None}
want167=enc(evidence167("fictional-independent-declaration-revision-receipt-evidence-desk",p166,p165));p167=pin(want167)
def check167(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want167 and digest==p167 and check166(prior,prior_digest,want165,p165)=="held_unresolved_review" else "held_scope"
assert check167(want167,p167,want166,p166)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad167=evidence167("fictional-independent-declaration-revision-receipt-evidence-desk",p166,p165);bad167[k]=val;r167=enc(bad167);assert check167(r167,pin(r167),want166,p166)=="held_scope"
assert check167(want167,p167,want165,p165)=="held_scope"
print("PEACE R167: six held, unresolved.")

v168=json.loads((here/"r168_evidence_decl.json").read_text(encoding="utf-8"))
raw168=(here/"r167_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw168)).encode()+b"\0"+raw168).hexdigest()==v168["parent_fixture_blob"]
assert v168["actual_people"]==0 and v168["actual_finance"] is v168["actual_approval"] is v168["empirical_peace_effect"] is None
def decl168(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v168["parent_fixture_blob"],"approval":None}
want168=enc(decl168("fictional-independent-receipt-evidence-declaration-desk",p167,p166));p168=pin(want168)
def check168(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want168 and digest==p168 and check167(prior,prior_digest,want166,p166)=="held_unresolved_review" else "held_scope"
assert check168(want168,p168,want167,p167)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad168=decl168("fictional-independent-receipt-evidence-declaration-desk",p167,p166);bad168[k]=val;r168=enc(bad168);assert check168(r168,pin(r168),want167,p167)=="held_scope"
assert check168(want168,p168,want166,p166)=="held_scope"
print("PEACE R168: six held, unresolved.")

v169=json.loads((here/"r169_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw169=(here/"r168_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw169)).encode()+b"\0"+raw169).hexdigest()==v169["parent_fixture_blob"]
assert v169["actual_people"]==0 and v169["actual_finance"] is v169["actual_approval"] is v169["empirical_peace_effect"] is None
def revision169(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v169["parent_fixture_blob"],"approval":None}
want169=enc(revision169("fictional-independent-evidence-declaration-revision-desk",p168,18));p169=pin(want169)
def check169(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want169 and digest==p169 and check168(prior,prior_digest,want167,p167)=="held_unresolved_review" else "held_scope"
assert check169(want169,p169,want168,p168)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",17),("revision",True),("source","wrong"),("approval",True)):
    bad169=revision169("fictional-independent-evidence-declaration-revision-desk",p168,18);bad169[k]=val;r169=enc(bad169);assert check169(r169,pin(r169),want168,p168)=="held_scope"
assert check169(want169,p169,want167,p167)=="held_scope"
print("PEACE R169: seven held, unresolved.")

v170=json.loads((here/"r170_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw170=(here/"r169_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw170)).encode()+b"\0"+raw170).hexdigest()==v170["parent_fixture_blob"]
assert v170["actual_people"]==0 and v170["actual_finance"] is v170["actual_approval"] is v170["empirical_peace_effect"] is None
def receipt170(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v170["parent_fixture_blob"],"approval":None}
want170=enc(receipt170("fictional-independent-evidence-declaration-revision-receipt-desk",p169,p168));p170=pin(want170)
def check170(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want170 and digest==p170 and check169(prior,prior_digest,want168,p168)=="held_unresolved_review" else "held_scope"
assert check170(want170,p170,want169,p169)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad170=receipt170("fictional-independent-evidence-declaration-revision-receipt-desk",p169,p168);bad170[k]=val;r170=enc(bad170);assert check170(r170,pin(r170),want169,p169)=="held_scope"
assert check170(want170,p170,want168,p168)=="held_scope"
print("PEACE R170: six held, unresolved.")

v171=json.loads((here/"r171_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw171=(here/"r170_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw171)).encode()+b"\0"+raw171).hexdigest()==v171["parent_fixture_blob"]
assert v171["actual_people"]==0 and v171["actual_finance"] is v171["actual_approval"] is v171["empirical_peace_effect"] is None
def evidence171(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v171["parent_fixture_blob"],"approval":None}
want171=enc(evidence171("fictional-independent-declaration-revision-receipt-evidence-desk",p170,p169));p171=pin(want171)
def check171(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want171 and digest==p171 and check170(prior,prior_digest,want169,p169)=="held_unresolved_review" else "held_scope"
assert check171(want171,p171,want170,p170)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad171=evidence171("fictional-independent-declaration-revision-receipt-evidence-desk",p170,p169);bad171[k]=val;r171=enc(bad171);assert check171(r171,pin(r171),want170,p170)=="held_scope"
assert check171(want171,p171,want169,p169)=="held_scope"
print("PEACE R171: six held, unresolved.")

v172=json.loads((here/"r172_evidence_decl.json").read_text(encoding="utf-8"))
raw172=(here/"r171_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw172)).encode()+b"\0"+raw172).hexdigest()==v172["parent_fixture_blob"]
assert v172["actual_people"]==0 and v172["actual_finance"] is v172["actual_approval"] is v172["empirical_peace_effect"] is None
def decl172(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v172["parent_fixture_blob"],"approval":None}
want172=enc(decl172("fictional-independent-receipt-evidence-declaration-desk",p171,p170));p172=pin(want172)
def check172(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want172 and digest==p172 and check171(prior,prior_digest,want170,p170)=="held_unresolved_review" else "held_scope"
assert check172(want172,p172,want171,p171)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad172=decl172("fictional-independent-receipt-evidence-declaration-desk",p171,p170);bad172[k]=val;r172=enc(bad172);assert check172(r172,pin(r172),want171,p171)=="held_scope"
assert check172(want172,p172,want170,p170)=="held_scope"
print("PEACE R172: six held, unresolved.")

v173=json.loads((here/"r173_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw173=(here/"r172_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw173)).encode()+b"\0"+raw173).hexdigest()==v173["parent_fixture_blob"]
assert v173["actual_people"]==0 and v173["actual_finance"] is v173["actual_approval"] is v173["empirical_peace_effect"] is None
def revision173(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v173["parent_fixture_blob"],"approval":None}
want173=enc(revision173("fictional-independent-evidence-declaration-revision-desk",p172,19));p173=pin(want173)
def check173(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want173 and digest==p173 and check172(prior,prior_digest,want171,p171)=="held_unresolved_review" else "held_scope"
assert check173(want173,p173,want172,p172)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",18),("revision",True),("source","wrong"),("approval",True)):
    bad173=revision173("fictional-independent-evidence-declaration-revision-desk",p172,19);bad173[k]=val;r173=enc(bad173);assert check173(r173,pin(r173),want172,p172)=="held_scope"
assert check173(want173,p173,want171,p171)=="held_scope"
print("PEACE R173: seven held, unresolved.")

v174=json.loads((here/"r174_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw174=(here/"r173_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw174)).encode()+b"\0"+raw174).hexdigest()==v174["parent_fixture_blob"]
assert v174["actual_people"]==0 and v174["actual_finance"] is v174["actual_approval"] is v174["empirical_peace_effect"] is None
def receipt174(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v174["parent_fixture_blob"],"approval":None}
want174=enc(receipt174("fictional-independent-evidence-declaration-revision-receipt-desk",p173,p172));p174=pin(want174)
def check174(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want174 and digest==p174 and check173(prior,prior_digest,want172,p172)=="held_unresolved_review" else "held_scope"
assert check174(want174,p174,want173,p173)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad174=receipt174("fictional-independent-evidence-declaration-revision-receipt-desk",p173,p172);bad174[k]=val;r174=enc(bad174);assert check174(r174,pin(r174),want173,p173)=="held_scope"
assert check174(want174,p174,want172,p172)=="held_scope"
print("PEACE R174: six held, unresolved.")

v175=json.loads((here/"r175_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw175=(here/"r174_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw175)).encode()+b"\0"+raw175).hexdigest()==v175["parent_fixture_blob"]
assert v175["actual_people"]==0 and v175["actual_finance"] is v175["actual_approval"] is v175["empirical_peace_effect"] is None
def evidence175(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v175["parent_fixture_blob"],"approval":None}
want175=enc(evidence175("fictional-independent-declaration-revision-receipt-evidence-desk",p174,p173));p175=pin(want175)
def check175(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want175 and digest==p175 and check174(prior,prior_digest,want173,p173)=="held_unresolved_review" else "held_scope"
assert check175(want175,p175,want174,p174)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad175=evidence175("fictional-independent-declaration-revision-receipt-evidence-desk",p174,p173);bad175[k]=val;r175=enc(bad175);assert check175(r175,pin(r175),want174,p174)=="held_scope"
assert check175(want175,p175,want173,p173)=="held_scope"
print("PEACE R175: six held, unresolved.")

v176=json.loads((here/"r176_evidence_decl.json").read_text(encoding="utf-8"))
raw176=(here/"r175_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw176)).encode()+b"\0"+raw176).hexdigest()==v176["parent_fixture_blob"]
assert v176["actual_people"]==0 and v176["actual_finance"] is v176["actual_approval"] is v176["empirical_peace_effect"] is None
def decl176(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v176["parent_fixture_blob"],"approval":None}
want176=enc(decl176("fictional-independent-receipt-evidence-declaration-desk",p175,p174));p176=pin(want176)
def check176(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want176 and digest==p176 and check175(prior,prior_digest,want174,p174)=="held_unresolved_review" else "held_scope"
assert check176(want176,p176,want175,p175)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad176=decl176("fictional-independent-receipt-evidence-declaration-desk",p175,p174);bad176[k]=val;r176=enc(bad176);assert check176(r176,pin(r176),want175,p175)=="held_scope"
assert check176(want176,p176,want174,p174)=="held_scope"
print("PEACE R176: six held, unresolved.")

v177=json.loads((here/"r177_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw177=(here/"r176_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw177)).encode()+b"\0"+raw177).hexdigest()==v177["parent_fixture_blob"]
assert v177["actual_people"]==0 and v177["actual_finance"] is v177["actual_approval"] is v177["empirical_peace_effect"] is None
def revision177(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v177["parent_fixture_blob"],"approval":None}
want177=enc(revision177("fictional-independent-evidence-declaration-revision-desk",p176,20));p177=pin(want177)
def check177(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want177 and digest==p177 and check176(prior,prior_digest,want175,p175)=="held_unresolved_review" else "held_scope"
assert check177(want177,p177,want176,p176)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",19),("revision",True),("source","wrong"),("approval",True)):
    bad177=revision177("fictional-independent-evidence-declaration-revision-desk",p176,20);bad177[k]=val;r177=enc(bad177);assert check177(r177,pin(r177),want176,p176)=="held_scope"
assert check177(want177,p177,want175,p175)=="held_scope"
print("PEACE R177: seven held, unresolved.")

v178=json.loads((here/"r178_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw178=(here/"r177_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw178)).encode()+b"\0"+raw178).hexdigest()==v178["parent_fixture_blob"]
assert v178["actual_people"]==0 and v178["actual_finance"] is v178["actual_approval"] is v178["empirical_peace_effect"] is None
def receipt178(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v178["parent_fixture_blob"],"approval":None}
want178=enc(receipt178("fictional-independent-evidence-declaration-revision-receipt-desk",p177,p176));p178=pin(want178)
def check178(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want178 and digest==p178 and check177(prior,prior_digest,want176,p176)=="held_unresolved_review" else "held_scope"
assert check178(want178,p178,want177,p177)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad178=receipt178("fictional-independent-evidence-declaration-revision-receipt-desk",p177,p176);bad178[k]=val;r178=enc(bad178);assert check178(r178,pin(r178),want177,p177)=="held_scope"
assert check178(want178,p178,want176,p176)=="held_scope"
print("PEACE R178: six held, unresolved.")

v179=json.loads((here/"r179_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw179=(here/"r178_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw179)).encode()+b"\0"+raw179).hexdigest()==v179["parent_fixture_blob"]
assert v179["actual_people"]==0 and v179["actual_finance"] is v179["actual_approval"] is v179["empirical_peace_effect"] is None
def evidence179(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v179["parent_fixture_blob"],"approval":None}
want179=enc(evidence179("fictional-independent-declaration-revision-receipt-evidence-desk",p178,p177));p179=pin(want179)
def check179(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want179 and digest==p179 and check178(prior,prior_digest,want177,p177)=="held_unresolved_review" else "held_scope"
assert check179(want179,p179,want178,p178)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad179=evidence179("fictional-independent-declaration-revision-receipt-evidence-desk",p178,p177);bad179[k]=val;r179=enc(bad179);assert check179(r179,pin(r179),want178,p178)=="held_scope"
assert check179(want179,p179,want177,p177)=="held_scope"
print("PEACE R179: six held, unresolved.")

v180=json.loads((here/"r180_evidence_decl.json").read_text(encoding="utf-8"))
raw180=(here/"r179_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw180)).encode()+b"\0"+raw180).hexdigest()==v180["parent_fixture_blob"]
assert v180["actual_people"]==0 and v180["actual_finance"] is v180["actual_approval"] is v180["empirical_peace_effect"] is None
def decl180(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v180["parent_fixture_blob"],"approval":None}
want180=enc(decl180("fictional-independent-receipt-evidence-declaration-desk",p179,p178));p180=pin(want180)
def check180(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want180 and digest==p180 and check179(prior,prior_digest,want178,p178)=="held_unresolved_review" else "held_scope"
assert check180(want180,p180,want179,p179)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad180=decl180("fictional-independent-receipt-evidence-declaration-desk",p179,p178);bad180[k]=val;r180=enc(bad180);assert check180(r180,pin(r180),want179,p179)=="held_scope"
assert check180(want180,p180,want178,p178)=="held_scope"
print("PEACE R180: six held, unresolved.")

v181=json.loads((here/"r181_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw181=(here/"r180_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw181)).encode()+b"\0"+raw181).hexdigest()==v181["parent_fixture_blob"]
assert v181["actual_people"]==0 and v181["actual_finance"] is v181["actual_approval"] is v181["empirical_peace_effect"] is None
def revision181(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v181["parent_fixture_blob"],"approval":None}
want181=enc(revision181("fictional-independent-evidence-declaration-revision-desk",p180,21));p181=pin(want181)
def check181(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want181 and digest==p181 and check180(prior,prior_digest,want179,p179)=="held_unresolved_review" else "held_scope"
assert check181(want181,p181,want180,p180)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",20),("revision",True),("source","wrong"),("approval",True)):
    bad181=revision181("fictional-independent-evidence-declaration-revision-desk",p180,21);bad181[k]=val;r181=enc(bad181);assert check181(r181,pin(r181),want180,p180)=="held_scope"
assert check181(want181,p181,want179,p179)=="held_scope"
print("PEACE R181: seven held, unresolved.")

v182=json.loads((here/"r182_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw182=(here/"r181_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw182)).encode()+b"\0"+raw182).hexdigest()==v182["parent_fixture_blob"]
assert v182["actual_people"]==0 and v182["actual_finance"] is v182["actual_approval"] is v182["empirical_peace_effect"] is None
def receipt182(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v182["parent_fixture_blob"],"approval":None}
want182=enc(receipt182("fictional-independent-evidence-declaration-revision-receipt-desk",p181,p180));p182=pin(want182)
def check182(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want182 and digest==p182 and check181(prior,prior_digest,want180,p180)=="held_unresolved_review" else "held_scope"
assert check182(want182,p182,want181,p181)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad182=receipt182("fictional-independent-evidence-declaration-revision-receipt-desk",p181,p180);bad182[k]=val;r182=enc(bad182);assert check182(r182,pin(r182),want181,p181)=="held_scope"
assert check182(want182,p182,want180,p180)=="held_scope"
print("PEACE R182: six held, unresolved.")

v183=json.loads((here/"r183_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw183=(here/"r182_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw183)).encode()+b"\0"+raw183).hexdigest()==v183["parent_fixture_blob"]
assert v183["actual_people"]==0 and v183["actual_finance"] is v183["actual_approval"] is v183["empirical_peace_effect"] is None
def evidence183(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v183["parent_fixture_blob"],"approval":None}
want183=enc(evidence183("fictional-independent-declaration-revision-receipt-evidence-desk",p182,p181));p183=pin(want183)
def check183(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want183 and digest==p183 and check182(prior,prior_digest,want181,p181)=="held_unresolved_review" else "held_scope"
assert check183(want183,p183,want182,p182)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad183=evidence183("fictional-independent-declaration-revision-receipt-evidence-desk",p182,p181);bad183[k]=val;r183=enc(bad183);assert check183(r183,pin(r183),want182,p182)=="held_scope"
assert check183(want183,p183,want181,p181)=="held_scope"
print("PEACE R183: six held, unresolved.")

v184=json.loads((here/"r184_evidence_decl.json").read_text(encoding="utf-8"))
raw184=(here/"r183_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw184)).encode()+b"\0"+raw184).hexdigest()==v184["parent_fixture_blob"]
assert v184["actual_people"]==0 and v184["actual_finance"] is v184["actual_approval"] is v184["empirical_peace_effect"] is None
def decl184(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v184["parent_fixture_blob"],"approval":None}
want184=enc(decl184("fictional-independent-receipt-evidence-declaration-desk",p183,p182));p184=pin(want184)
def check184(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want184 and digest==p184 and check183(prior,prior_digest,want182,p182)=="held_unresolved_review" else "held_scope"
assert check184(want184,p184,want183,p183)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad184=decl184("fictional-independent-receipt-evidence-declaration-desk",p183,p182);bad184[k]=val;r184=enc(bad184);assert check184(r184,pin(r184),want183,p183)=="held_scope"
assert check184(want184,p184,want182,p182)=="held_scope"
print("PEACE R184: six held, unresolved.")

v185=json.loads((here/"r185_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw185=(here/"r184_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw185)).encode()+b"\0"+raw185).hexdigest()==v185["parent_fixture_blob"]
assert v185["actual_people"]==0 and v185["actual_finance"] is v185["actual_approval"] is v185["empirical_peace_effect"] is None
def revision185(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v185["parent_fixture_blob"],"approval":None}
want185=enc(revision185("fictional-independent-evidence-declaration-revision-desk",p184,22));p185=pin(want185)
def check185(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want185 and digest==p185 and check184(prior,prior_digest,want183,p183)=="held_unresolved_review" else "held_scope"
assert check185(want185,p185,want184,p184)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",21),("revision",True),("source","wrong"),("approval",True)):
    bad185=revision185("fictional-independent-evidence-declaration-revision-desk",p184,22);bad185[k]=val;r185=enc(bad185);assert check185(r185,pin(r185),want184,p184)=="held_scope"
assert check185(want185,p185,want183,p183)=="held_scope"
print("PEACE R185: seven held, unresolved.")

v186=json.loads((here/"r186_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw186=(here/"r185_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw186)).encode()+b"\0"+raw186).hexdigest()==v186["parent_fixture_blob"]
assert v186["actual_people"]==0 and v186["actual_finance"] is v186["actual_approval"] is v186["empirical_peace_effect"] is None
def receipt186(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v186["parent_fixture_blob"],"approval":None}
want186=enc(receipt186("fictional-independent-evidence-declaration-revision-receipt-desk",p185,p184));p186=pin(want186)
def check186(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want186 and digest==p186 and check185(prior,prior_digest,want184,p184)=="held_unresolved_review" else "held_scope"
assert check186(want186,p186,want185,p185)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad186=receipt186("fictional-independent-evidence-declaration-revision-receipt-desk",p185,p184);bad186[k]=val;r186=enc(bad186);assert check186(r186,pin(r186),want185,p185)=="held_scope"
assert check186(want186,p186,want184,p184)=="held_scope"
print("PEACE R186: six held, unresolved.")

v187=json.loads((here/"r187_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw187=(here/"r186_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw187)).encode()+b"\0"+raw187).hexdigest()==v187["parent_fixture_blob"]
assert v187["actual_people"]==0 and v187["actual_finance"] is v187["actual_approval"] is v187["empirical_peace_effect"] is None
def evidence187(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v187["parent_fixture_blob"],"approval":None}
want187=enc(evidence187("fictional-independent-declaration-revision-receipt-evidence-desk",p186,p185));p187=pin(want187)
def check187(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want187 and digest==p187 and check186(prior,prior_digest,want185,p185)=="held_unresolved_review" else "held_scope"
assert check187(want187,p187,want186,p186)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad187=evidence187("fictional-independent-declaration-revision-receipt-evidence-desk",p186,p185);bad187[k]=val;r187=enc(bad187);assert check187(r187,pin(r187),want186,p186)=="held_scope"
assert check187(want187,p187,want185,p185)=="held_scope"
print("PEACE R187: six held, unresolved.")

v188=json.loads((here/"r188_evidence_decl.json").read_text(encoding="utf-8"))
raw188=(here/"r187_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw188)).encode()+b"\0"+raw188).hexdigest()==v188["parent_fixture_blob"]
assert v188["actual_people"]==0 and v188["actual_finance"] is v188["actual_approval"] is v188["empirical_peace_effect"] is None
def decl188(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v188["parent_fixture_blob"],"approval":None}
want188=enc(decl188("fictional-independent-receipt-evidence-declaration-desk",p187,p186));p188=pin(want188)
def check188(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want188 and digest==p188 and check187(prior,prior_digest,want186,p186)=="held_unresolved_review" else "held_scope"
assert check188(want188,p188,want187,p187)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad188=decl188("fictional-independent-receipt-evidence-declaration-desk",p187,p186);bad188[k]=val;r188=enc(bad188);assert check188(r188,pin(r188),want187,p187)=="held_scope"
assert check188(want188,p188,want186,p186)=="held_scope"
print("PEACE R188: six held, unresolved.")

v189=json.loads((here/"r189_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw189=(here/"r188_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw189)).encode()+b"\0"+raw189).hexdigest()==v189["parent_fixture_blob"]
assert v189["actual_people"]==0 and v189["actual_finance"] is v189["actual_approval"] is v189["empirical_peace_effect"] is None
def revision189(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v189["parent_fixture_blob"],"approval":None}
want189=enc(revision189("fictional-independent-evidence-declaration-revision-desk",p188,23));p189=pin(want189)
def check189(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want189 and digest==p189 and check188(prior,prior_digest,want187,p187)=="held_unresolved_review" else "held_scope"
assert check189(want189,p189,want188,p188)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",22),("revision",True),("source","wrong"),("approval",True)):
    bad189=revision189("fictional-independent-evidence-declaration-revision-desk",p188,23);bad189[k]=val;r189=enc(bad189);assert check189(r189,pin(r189),want188,p188)=="held_scope"
assert check189(want189,p189,want187,p187)=="held_scope"
print("PEACE R189: seven held, unresolved.")

v190=json.loads((here/"r190_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw190=(here/"r189_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw190)).encode()+b"\0"+raw190).hexdigest()==v190["parent_fixture_blob"]
assert v190["actual_people"]==0 and v190["actual_finance"] is v190["actual_approval"] is v190["empirical_peace_effect"] is None
def receipt190(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v190["parent_fixture_blob"],"approval":None}
want190=enc(receipt190("fictional-independent-evidence-declaration-revision-receipt-desk",p189,p188));p190=pin(want190)
def check190(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want190 and digest==p190 and check189(prior,prior_digest,want188,p188)=="held_unresolved_review" else "held_scope"
assert check190(want190,p190,want189,p189)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad190=receipt190("fictional-independent-evidence-declaration-revision-receipt-desk",p189,p188);bad190[k]=val;r190=enc(bad190);assert check190(r190,pin(r190),want189,p189)=="held_scope"
assert check190(want190,p190,want188,p188)=="held_scope"
print("PEACE R190: six held, unresolved.")

v191=json.loads((here/"r191_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw191=(here/"r190_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw191)).encode()+b"\0"+raw191).hexdigest()==v191["parent_fixture_blob"]
assert v191["actual_people"]==0 and v191["actual_finance"] is v191["actual_approval"] is v191["empirical_peace_effect"] is None
def evidence191(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v191["parent_fixture_blob"],"approval":None}
want191=enc(evidence191("fictional-independent-declaration-revision-receipt-evidence-desk",p190,p189));p191=pin(want191)
def check191(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want191 and digest==p191 and check190(prior,prior_digest,want189,p189)=="held_unresolved_review" else "held_scope"
assert check191(want191,p191,want190,p190)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad191=evidence191("fictional-independent-declaration-revision-receipt-evidence-desk",p190,p189);bad191[k]=val;r191=enc(bad191);assert check191(r191,pin(r191),want190,p190)=="held_scope"
assert check191(want191,p191,want189,p189)=="held_scope"
print("PEACE R191: six held, unresolved.")

v192=json.loads((here/"r192_evidence_decl.json").read_text(encoding="utf-8"))
raw192=(here/"r191_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw192)).encode()+b"\0"+raw192).hexdigest()==v192["parent_fixture_blob"]
assert v192["actual_people"]==0 and v192["actual_finance"] is v192["actual_approval"] is v192["empirical_peace_effect"] is None
def decl192(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v192["parent_fixture_blob"],"approval":None}
want192=enc(decl192("fictional-independent-receipt-evidence-declaration-desk",p191,p190));p192=pin(want192)
def check192(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want192 and digest==p192 and check191(prior,prior_digest,want190,p190)=="held_unresolved_review" else "held_scope"
assert check192(want192,p192,want191,p191)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad192=decl192("fictional-independent-receipt-evidence-declaration-desk",p191,p190);bad192[k]=val;r192=enc(bad192);assert check192(r192,pin(r192),want191,p191)=="held_scope"
assert check192(want192,p192,want190,p190)=="held_scope"
print("PEACE R192: six held, unresolved.")

v193=json.loads((here/"r193_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw193=(here/"r192_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw193)).encode()+b"\0"+raw193).hexdigest()==v193["parent_fixture_blob"]
assert v193["actual_people"]==0 and v193["actual_finance"] is v193["actual_approval"] is v193["empirical_peace_effect"] is None
def revision193(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v193["parent_fixture_blob"],"approval":None}
want193=enc(revision193("fictional-independent-evidence-declaration-revision-desk",p192,24));p193=pin(want193)
def check193(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want193 and digest==p193 and check192(prior,prior_digest,want191,p191)=="held_unresolved_review" else "held_scope"
assert check193(want193,p193,want192,p192)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",23),("revision",True),("source","wrong"),("approval",True)):
    bad193=revision193("fictional-independent-evidence-declaration-revision-desk",p192,24);bad193[k]=val;r193=enc(bad193);assert check193(r193,pin(r193),want192,p192)=="held_scope"
assert check193(want193,p193,want191,p191)=="held_scope"
print("PEACE R193: seven held, unresolved.")

v194=json.loads((here/"r194_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw194=(here/"r193_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw194)).encode()+b"\0"+raw194).hexdigest()==v194["parent_fixture_blob"]
assert v194["actual_people"]==0 and v194["actual_finance"] is v194["actual_approval"] is v194["empirical_peace_effect"] is None
def receipt194(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v194["parent_fixture_blob"],"approval":None}
want194=enc(receipt194("fictional-independent-evidence-declaration-revision-receipt-desk",p193,p192));p194=pin(want194)
def check194(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want194 and digest==p194 and check193(prior,prior_digest,want192,p192)=="held_unresolved_review" else "held_scope"
assert check194(want194,p194,want193,p193)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad194=receipt194("fictional-independent-evidence-declaration-revision-receipt-desk",p193,p192);bad194[k]=val;r194=enc(bad194);assert check194(r194,pin(r194),want193,p193)=="held_scope"
assert check194(want194,p194,want192,p192)=="held_scope"
print("PEACE R194: six held, unresolved.")

v195=json.loads((here/"r195_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw195=(here/"r194_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw195)).encode()+b"\0"+raw195).hexdigest()==v195["parent_fixture_blob"]
assert v195["actual_people"]==0 and v195["actual_finance"] is v195["actual_approval"] is v195["empirical_peace_effect"] is None
def evidence195(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v195["parent_fixture_blob"],"approval":None}
want195=enc(evidence195("fictional-independent-declaration-revision-receipt-evidence-desk",p194,p193));p195=pin(want195)
def check195(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want195 and digest==p195 and check194(prior,prior_digest,want193,p193)=="held_unresolved_review" else "held_scope"
assert check195(want195,p195,want194,p194)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad195=evidence195("fictional-independent-declaration-revision-receipt-evidence-desk",p194,p193);bad195[k]=val;r195=enc(bad195);assert check195(r195,pin(r195),want194,p194)=="held_scope"
assert check195(want195,p195,want193,p193)=="held_scope"
print("PEACE R195: six held, unresolved.")

v196=json.loads((here/"r196_evidence_decl.json").read_text(encoding="utf-8"))
raw196=(here/"r195_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw196)).encode()+b"\0"+raw196).hexdigest()==v196["parent_fixture_blob"]
assert v196["actual_people"]==0 and v196["actual_finance"] is v196["actual_approval"] is v196["empirical_peace_effect"] is None
def decl196(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v196["parent_fixture_blob"],"approval":None}
want196=enc(decl196("fictional-independent-receipt-evidence-declaration-desk",p195,p194));p196=pin(want196)
def check196(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want196 and digest==p196 and check195(prior,prior_digest,want194,p194)=="held_unresolved_review" else "held_scope"
assert check196(want196,p196,want195,p195)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad196=decl196("fictional-independent-receipt-evidence-declaration-desk",p195,p194);bad196[k]=val;r196=enc(bad196);assert check196(r196,pin(r196),want195,p195)=="held_scope"
assert check196(want196,p196,want194,p194)=="held_scope"
print("PEACE R196: six held, unresolved.")

v197=json.loads((here/"r197_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw197=(here/"r196_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw197)).encode()+b"\0"+raw197).hexdigest()==v197["parent_fixture_blob"]
assert v197["actual_people"]==0 and v197["actual_finance"] is v197["actual_approval"] is v197["empirical_peace_effect"] is None
def revision197(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v197["parent_fixture_blob"],"approval":None}
want197=enc(revision197("fictional-independent-evidence-declaration-revision-desk",p196,25));p197=pin(want197)
def check197(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want197 and digest==p197 and check196(prior,prior_digest,want195,p195)=="held_unresolved_review" else "held_scope"
assert check197(want197,p197,want196,p196)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",24),("revision",True),("source","wrong"),("approval",True)):
    bad197=revision197("fictional-independent-evidence-declaration-revision-desk",p196,25);bad197[k]=val;r197=enc(bad197);assert check197(r197,pin(r197),want196,p196)=="held_scope"
assert check197(want197,p197,want195,p195)=="held_scope"
print("PEACE R197: seven held, unresolved.")

v198=json.loads((here/"r198_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw198=(here/"r197_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw198)).encode()+b"\0"+raw198).hexdigest()==v198["parent_fixture_blob"]
assert v198["actual_people"]==0 and v198["actual_finance"] is v198["actual_approval"] is v198["empirical_peace_effect"] is None
def receipt198(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v198["parent_fixture_blob"],"approval":None}
want198=enc(receipt198("fictional-independent-evidence-declaration-revision-receipt-desk",p197,p196));p198=pin(want198)
def check198(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want198 and digest==p198 and check197(prior,prior_digest,want196,p196)=="held_unresolved_review" else "held_scope"
assert check198(want198,p198,want197,p197)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad198=receipt198("fictional-independent-evidence-declaration-revision-receipt-desk",p197,p196);bad198[k]=val;r198=enc(bad198);assert check198(r198,pin(r198),want197,p197)=="held_scope"
assert check198(want198,p198,want196,p196)=="held_scope"
print("PEACE R198: six held, unresolved.")

v199=json.loads((here/"r199_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw199=(here/"r198_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw199)).encode()+b"\0"+raw199).hexdigest()==v199["parent_fixture_blob"]
assert v199["actual_people"]==0 and v199["actual_finance"] is v199["actual_approval"] is v199["empirical_peace_effect"] is None
def evidence199(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v199["parent_fixture_blob"],"approval":None}
want199=enc(evidence199("fictional-independent-declaration-revision-receipt-evidence-desk",p198,p197));p199=pin(want199)
def check199(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want199 and digest==p199 and check198(prior,prior_digest,want197,p197)=="held_unresolved_review" else "held_scope"
assert check199(want199,p199,want198,p198)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad199=evidence199("fictional-independent-declaration-revision-receipt-evidence-desk",p198,p197);bad199[k]=val;r199=enc(bad199);assert check199(r199,pin(r199),want198,p198)=="held_scope"
assert check199(want199,p199,want197,p197)=="held_scope"
print("PEACE R199: six held, unresolved.")

v200=json.loads((here/"r200_evidence_decl.json").read_text(encoding="utf-8"))
raw200=(here/"r199_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw200)).encode()+b"\0"+raw200).hexdigest()==v200["parent_fixture_blob"]
assert v200["actual_people"]==0 and v200["actual_finance"] is v200["actual_approval"] is v200["empirical_peace_effect"] is None
def decl200(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v200["parent_fixture_blob"],"approval":None}
want200=enc(decl200("fictional-independent-receipt-evidence-declaration-desk",p199,p198));p200=pin(want200)
def check200(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want200 and digest==p200 and check199(prior,prior_digest,want198,p198)=="held_unresolved_review" else "held_scope"
assert check200(want200,p200,want199,p199)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad200=decl200("fictional-independent-receipt-evidence-declaration-desk",p199,p198);bad200[k]=val;r200=enc(bad200);assert check200(r200,pin(r200),want199,p199)=="held_scope"
assert check200(want200,p200,want198,p198)=="held_scope"
print("PEACE R200: six held, unresolved.")

v201=json.loads((here/"r201_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw201=(here/"r200_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw201)).encode()+b"\0"+raw201).hexdigest()==v201["parent_fixture_blob"]
assert v201["actual_people"]==0 and v201["actual_finance"] is v201["actual_approval"] is v201["empirical_peace_effect"] is None
def revision201(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v201["parent_fixture_blob"],"approval":None}
want201=enc(revision201("fictional-independent-evidence-declaration-revision-desk",p200,26));p201=pin(want201)
def check201(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want201 and digest==p201 and check200(prior,prior_digest,want199,p199)=="held_unresolved_review" else "held_scope"
assert check201(want201,p201,want200,p200)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",25),("revision",True),("source","wrong"),("approval",True)):
    bad201=revision201("fictional-independent-evidence-declaration-revision-desk",p200,26);bad201[k]=val;r201=enc(bad201);assert check201(r201,pin(r201),want200,p200)=="held_scope"
assert check201(want201,p201,want199,p199)=="held_scope"
print("PEACE R201: seven held, unresolved.")

v202=json.loads((here/"r202_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw202=(here/"r201_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw202)).encode()+b"\0"+raw202).hexdigest()==v202["parent_fixture_blob"]
assert v202["actual_people"]==0 and v202["actual_finance"] is v202["actual_approval"] is v202["empirical_peace_effect"] is None
def receipt202(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v202["parent_fixture_blob"],"approval":None}
want202=enc(receipt202("fictional-independent-evidence-declaration-revision-receipt-desk",p201,p200));p202=pin(want202)
def check202(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want202 and digest==p202 and check201(prior,prior_digest,want200,p200)=="held_unresolved_review" else "held_scope"
assert check202(want202,p202,want201,p201)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad202=receipt202("fictional-independent-evidence-declaration-revision-receipt-desk",p201,p200);bad202[k]=val;r202=enc(bad202);assert check202(r202,pin(r202),want201,p201)=="held_scope"
assert check202(want202,p202,want200,p200)=="held_scope"
print("PEACE R202: six held, unresolved.")

v203=json.loads((here/"r203_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw203=(here/"r202_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw203)).encode()+b"\0"+raw203).hexdigest()==v203["parent_fixture_blob"]
assert v203["actual_people"]==0 and v203["actual_finance"] is v203["actual_approval"] is v203["empirical_peace_effect"] is None
def evidence203(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v203["parent_fixture_blob"],"approval":None}
want203=enc(evidence203("fictional-independent-declaration-revision-receipt-evidence-desk",p202,p201));p203=pin(want203)
def check203(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want203 and digest==p203 and check202(prior,prior_digest,want201,p201)=="held_unresolved_review" else "held_scope"
assert check203(want203,p203,want202,p202)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad203=evidence203("fictional-independent-declaration-revision-receipt-evidence-desk",p202,p201);bad203[k]=val;r203=enc(bad203);assert check203(r203,pin(r203),want202,p202)=="held_scope"
assert check203(want203,p203,want201,p201)=="held_scope"
print("PEACE R203: six held, unresolved.")

v204=json.loads((here/"r204_evidence_decl.json").read_text(encoding="utf-8"))
raw204=(here/"r203_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw204)).encode()+b"\0"+raw204).hexdigest()==v204["parent_fixture_blob"]
assert v204["actual_people"]==0 and v204["actual_finance"] is v204["actual_approval"] is v204["empirical_peace_effect"] is None
def decl204(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v204["parent_fixture_blob"],"approval":None}
want204=enc(decl204("fictional-independent-receipt-evidence-declaration-desk",p203,p202));p204=pin(want204)
def check204(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want204 and digest==p204 and check203(prior,prior_digest,want202,p202)=="held_unresolved_review" else "held_scope"
assert check204(want204,p204,want203,p203)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad204=decl204("fictional-independent-receipt-evidence-declaration-desk",p203,p202);bad204[k]=val;r204=enc(bad204);assert check204(r204,pin(r204),want203,p203)=="held_scope"
assert check204(want204,p204,want202,p202)=="held_scope"
print("PEACE R204: six held, unresolved.")

v205=json.loads((here/"r205_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw205=(here/"r204_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw205)).encode()+b"\0"+raw205).hexdigest()==v205["parent_fixture_blob"]
assert v205["actual_people"]==0 and v205["actual_finance"] is v205["actual_approval"] is v205["empirical_peace_effect"] is None
def revision205(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v205["parent_fixture_blob"],"approval":None}
want205=enc(revision205("fictional-independent-evidence-declaration-revision-desk",p204,27));p205=pin(want205)
def check205(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want205 and digest==p205 and check204(prior,prior_digest,want203,p203)=="held_unresolved_review" else "held_scope"
assert check205(want205,p205,want204,p204)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",26),("revision",True),("source","wrong"),("approval",True)):
    bad205=revision205("fictional-independent-evidence-declaration-revision-desk",p204,27);bad205[k]=val;r205=enc(bad205);assert check205(r205,pin(r205),want204,p204)=="held_scope"
assert check205(want205,p205,want203,p203)=="held_scope"
print("PEACE R205: seven held, unresolved.")

v206=json.loads((here/"r206_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw206=(here/"r205_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw206)).encode()+b"\0"+raw206).hexdigest()==v206["parent_fixture_blob"]
assert v206["actual_people"]==0 and v206["actual_finance"] is v206["actual_approval"] is v206["empirical_peace_effect"] is None
def receipt206(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v206["parent_fixture_blob"],"approval":None}
want206=enc(receipt206("fictional-independent-evidence-declaration-revision-receipt-desk",p205,p204));p206=pin(want206)
def check206(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want206 and digest==p206 and check205(prior,prior_digest,want204,p204)=="held_unresolved_review" else "held_scope"
assert check206(want206,p206,want205,p205)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad206=receipt206("fictional-independent-evidence-declaration-revision-receipt-desk",p205,p204);bad206[k]=val;r206=enc(bad206);assert check206(r206,pin(r206),want205,p205)=="held_scope"
assert check206(want206,p206,want204,p204)=="held_scope"
print("PEACE R206: six held, unresolved.")

v207=json.loads((here/"r207_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw207=(here/"r206_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw207)).encode()+b"\0"+raw207).hexdigest()==v207["parent_fixture_blob"]
assert v207["actual_people"]==0 and v207["actual_finance"] is v207["actual_approval"] is v207["empirical_peace_effect"] is None
def evidence207(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v207["parent_fixture_blob"],"approval":None}
want207=enc(evidence207("fictional-independent-declaration-revision-receipt-evidence-desk",p206,p205));p207=pin(want207)
def check207(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want207 and digest==p207 and check206(prior,prior_digest,want205,p205)=="held_unresolved_review" else "held_scope"
assert check207(want207,p207,want206,p206)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad207=evidence207("fictional-independent-declaration-revision-receipt-evidence-desk",p206,p205);bad207[k]=val;r207=enc(bad207);assert check207(r207,pin(r207),want206,p206)=="held_scope"
assert check207(want207,p207,want205,p205)=="held_scope"
print("PEACE R207: six held, unresolved.")

v208=json.loads((here/"r208_evidence_decl.json").read_text(encoding="utf-8"))
raw208=(here/"r207_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw208)).encode()+b"\0"+raw208).hexdigest()==v208["parent_fixture_blob"]
assert v208["actual_people"]==0 and v208["actual_finance"] is v208["actual_approval"] is v208["empirical_peace_effect"] is None
def decl208(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v208["parent_fixture_blob"],"approval":None}
want208=enc(decl208("fictional-independent-receipt-evidence-declaration-desk",p207,p206));p208=pin(want208)
def check208(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want208 and digest==p208 and check207(prior,prior_digest,want206,p206)=="held_unresolved_review" else "held_scope"
assert check208(want208,p208,want207,p207)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad208=decl208("fictional-independent-receipt-evidence-declaration-desk",p207,p206);bad208[k]=val;r208=enc(bad208);assert check208(r208,pin(r208),want207,p207)=="held_scope"
assert check208(want208,p208,want206,p206)=="held_scope"
print("PEACE R208: six held, unresolved.")

v209=json.loads((here/"r209_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw209=(here/"r208_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw209)).encode()+b"\0"+raw209).hexdigest()==v209["parent_fixture_blob"]
assert v209["actual_people"]==0 and v209["actual_finance"] is v209["actual_approval"] is v209["empirical_peace_effect"] is None
def revision209(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v209["parent_fixture_blob"],"approval":None}
want209=enc(revision209("fictional-independent-evidence-declaration-revision-desk",p208,28));p209=pin(want209)
def check209(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want209 and digest==p209 and check208(prior,prior_digest,want207,p207)=="held_unresolved_review" else "held_scope"
assert check209(want209,p209,want208,p208)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",27),("revision",True),("source","wrong"),("approval",True)):
    bad209=revision209("fictional-independent-evidence-declaration-revision-desk",p208,28);bad209[k]=val;r209=enc(bad209);assert check209(r209,pin(r209),want208,p208)=="held_scope"
assert check209(want209,p209,want207,p207)=="held_scope"
print("PEACE R209: seven held, unresolved.")

v210=json.loads((here/"r210_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw210=(here/"r209_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw210)).encode()+b"\0"+raw210).hexdigest()==v210["parent_fixture_blob"]
assert v210["actual_people"]==0 and v210["actual_finance"] is v210["actual_approval"] is v210["empirical_peace_effect"] is None
def receipt210(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v210["parent_fixture_blob"],"approval":None}
want210=enc(receipt210("fictional-independent-evidence-declaration-revision-receipt-desk",p209,p208));p210=pin(want210)
def check210(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want210 and digest==p210 and check209(prior,prior_digest,want208,p208)=="held_unresolved_review" else "held_scope"
assert check210(want210,p210,want209,p209)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad210=receipt210("fictional-independent-evidence-declaration-revision-receipt-desk",p209,p208);bad210[k]=val;r210=enc(bad210);assert check210(r210,pin(r210),want209,p209)=="held_scope"
assert check210(want210,p210,want208,p208)=="held_scope"
print("PEACE R210: six held, unresolved.")

v211=json.loads((here/"r211_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw211=(here/"r210_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw211)).encode()+b"\0"+raw211).hexdigest()==v211["parent_fixture_blob"]
assert v211["actual_people"]==0 and v211["actual_finance"] is v211["actual_approval"] is v211["empirical_peace_effect"] is None
def evidence211(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v211["parent_fixture_blob"],"approval":None}
want211=enc(evidence211("fictional-independent-declaration-revision-receipt-evidence-desk",p210,p209));p211=pin(want211)
def check211(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want211 and digest==p211 and check210(prior,prior_digest,want209,p209)=="held_unresolved_review" else "held_scope"
assert check211(want211,p211,want210,p210)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad211=evidence211("fictional-independent-declaration-revision-receipt-evidence-desk",p210,p209);bad211[k]=val;r211=enc(bad211);assert check211(r211,pin(r211),want210,p210)=="held_scope"
assert check211(want211,p211,want209,p209)=="held_scope"
print("PEACE R211: six held, unresolved.")

v212=json.loads((here/"r212_evidence_decl.json").read_text(encoding="utf-8"))
raw212=(here/"r211_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw212)).encode()+b"\0"+raw212).hexdigest()==v212["parent_fixture_blob"]
assert v212["actual_people"]==0 and v212["actual_finance"] is v212["actual_approval"] is v212["empirical_peace_effect"] is None
def decl212(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v212["parent_fixture_blob"],"approval":None}
want212=enc(decl212("fictional-independent-receipt-evidence-declaration-desk",p211,p210));p212=pin(want212)
def check212(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want212 and digest==p212 and check211(prior,prior_digest,want210,p210)=="held_unresolved_review" else "held_scope"
assert check212(want212,p212,want211,p211)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad212=decl212("fictional-independent-receipt-evidence-declaration-desk",p211,p210);bad212[k]=val;r212=enc(bad212);assert check212(r212,pin(r212),want211,p211)=="held_scope"
assert check212(want212,p212,want210,p210)=="held_scope"
print("PEACE R212: six held, unresolved.")

v213=json.loads((here/"r213_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw213=(here/"r212_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw213)).encode()+b"\0"+raw213).hexdigest()==v213["parent_fixture_blob"]
assert v213["actual_people"]==0 and v213["actual_finance"] is v213["actual_approval"] is v213["empirical_peace_effect"] is None
def revision213(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v213["parent_fixture_blob"],"approval":None}
want213=enc(revision213("fictional-independent-evidence-declaration-revision-desk",p212,29));p213=pin(want213)
def check213(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want213 and digest==p213 and check212(prior,prior_digest,want211,p211)=="held_unresolved_review" else "held_scope"
assert check213(want213,p213,want212,p212)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",28),("revision",True),("source","wrong"),("approval",True)):
    bad213=revision213("fictional-independent-evidence-declaration-revision-desk",p212,29);bad213[k]=val;r213=enc(bad213);assert check213(r213,pin(r213),want212,p212)=="held_scope"
assert check213(want213,p213,want211,p211)=="held_scope"
print("PEACE R213: seven held, unresolved.")

v214=json.loads((here/"r214_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw214=(here/"r213_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw214)).encode()+b"\0"+raw214).hexdigest()==v214["parent_fixture_blob"]
assert v214["actual_people"]==0 and v214["actual_finance"] is v214["actual_approval"] is v214["empirical_peace_effect"] is None
def receipt214(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v214["parent_fixture_blob"],"approval":None}
want214=enc(receipt214("fictional-independent-evidence-declaration-revision-receipt-desk",p213,p212));p214=pin(want214)
def check214(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want214 and digest==p214 and check213(prior,prior_digest,want212,p212)=="held_unresolved_review" else "held_scope"
assert check214(want214,p214,want213,p213)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad214=receipt214("fictional-independent-evidence-declaration-revision-receipt-desk",p213,p212);bad214[k]=val;r214=enc(bad214);assert check214(r214,pin(r214),want213,p213)=="held_scope"
assert check214(want214,p214,want212,p212)=="held_scope"
print("PEACE R214: six held, unresolved.")

v215=json.loads((here/"r215_decl_revision_receipt_evidence.json").read_text(encoding="utf-8"))
raw215=(here/"r214_decl_revision_receipt.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw215)).encode()+b"\0"+raw215).hexdigest()==v215["parent_fixture_blob"]
assert v215["actual_people"]==0 and v215["actual_finance"] is v215["actual_approval"] is v215["empirical_peace_effect"] is None
def evidence215(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":v215["parent_fixture_blob"],"approval":None}
want215=enc(evidence215("fictional-independent-declaration-revision-receipt-evidence-desk",p214,p213));p215=pin(want215)
def check215(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want215 and digest==p215 and check214(prior,prior_digest,want213,p213)=="held_unresolved_review" else "held_scope"
assert check215(want215,p215,want214,p214)=="held_unresolved_review"
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong"),("approval",True)):
    bad215=evidence215("fictional-independent-declaration-revision-receipt-evidence-desk",p214,p213);bad215[k]=val;r215=enc(bad215);assert check215(r215,pin(r215),want214,p214)=="held_scope"
assert check215(want215,p215,want213,p213)=="held_scope"
print("PEACE R215: six held, unresolved.")

v216=json.loads((here/"r216_evidence_decl.json").read_text(encoding="utf-8"))
raw216=(here/"r215_decl_revision_receipt_evidence.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw216)).encode()+b"\0"+raw216).hexdigest()==v216["parent_fixture_blob"]
assert v216["actual_people"]==0 and v216["actual_finance"] is v216["actual_approval"] is v216["empirical_peace_effect"] is None
def decl216(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":v216["parent_fixture_blob"],"approval":None}
want216=enc(decl216("fictional-independent-receipt-evidence-declaration-desk",p215,p214));p216=pin(want216)
def check216(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want216 and digest==p216 and check215(prior,prior_digest,want214,p214)=="held_unresolved_review" else "held_scope"
assert check216(want216,p216,want215,p215)=="held_unresolved_review"
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong"),("approval",True)):
    bad216=decl216("fictional-independent-receipt-evidence-declaration-desk",p215,p214);bad216[k]=val;r216=enc(bad216);assert check216(r216,pin(r216),want215,p215)=="held_scope"
assert check216(want216,p216,want214,p214)=="held_scope"
print("PEACE R216: six held, unresolved.")

v217=json.loads((here/"r217_evidence_decl_revision.json").read_text(encoding="utf-8"))
raw217=(here/"r216_evidence_decl.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw217)).encode()+b"\0"+raw217).hexdigest()==v217["parent_fixture_blob"]
assert v217["actual_people"]==0 and v217["actual_finance"] is v217["actual_approval"] is v217["empirical_peace_effect"] is None
def revision217(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"declaration_digest":decl_pin,"revision":revision,"source":v217["parent_fixture_blob"],"approval":None}
want217=enc(revision217("fictional-independent-evidence-declaration-revision-desk",p216,30));p217=pin(want217)
def check217(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want217 and digest==p217 and check216(prior,prior_digest,want215,p215)=="held_unresolved_review" else "held_scope"
assert check217(want217,p217,want216,p216)=="held_unresolved_review"
for k,val in (("role","requester"),("declaration_digest","wrong"),("revision",29),("revision",True),("source","wrong"),("approval",True)):
    bad217=revision217("fictional-independent-evidence-declaration-revision-desk",p216,30);bad217[k]=val;r217=enc(bad217);assert check217(r217,pin(r217),want216,p216)=="held_scope"
assert check217(want217,p217,want215,p215)=="held_scope"
print("PEACE R217: seven held, unresolved.")

v218=json.loads((here/"r218_decl_revision_receipt.json").read_text(encoding="utf-8"))
raw218=(here/"r217_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw218)).encode()+b"\0"+raw218).hexdigest()==v218["parent_fixture_blob"]
assert v218["actual_people"]==0 and v218["actual_finance"] is v218["actual_approval"] is v218["empirical_peace_effect"] is None
def receipt218(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":v218["parent_fixture_blob"],"approval":None}
want218=enc(receipt218("fictional-independent-evidence-declaration-revision-receipt-desk",p217,p216));p218=pin(want218)
def check218(raw,digest,prior,prior_digest):
    return "held_unresolved_review" if raw==want218 and digest==p218 and check217(prior,prior_digest,want216,p216)=="held_unresolved_review" else "held_scope"
assert check218(want218,p218,want217,p217)=="held_unresolved_review"
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong"),("approval",True)):
    bad218=receipt218("fictional-independent-evidence-declaration-revision-receipt-desk",p217,p216);bad218[k]=val;r218=enc(bad218);assert check218(r218,pin(r218),want217,p217)=="held_scope"
assert check218(want218,p218,want216,p216)=="held_scope"
print("PEACE R218: six held, unresolved.")
