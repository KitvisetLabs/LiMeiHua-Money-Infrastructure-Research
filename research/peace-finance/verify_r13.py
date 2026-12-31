from pathlib import Path
import json,hashlib
p=json.loads(Path(__file__).with_name("r13_role_vector.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def pin(x):return hashlib.sha256(x).hexdigest()
v=pin(enc(p["expected_vector"]));stale=pin(enc(p["stale_vector"]))
assert v!=stale
def receipt(scope,digest):return enc(dict(scope,vector_digest=digest))
rq,rv=[receipt(p[k],v) for k in ("request_scope","review_scope")]
def check(a,ap,b,bp):
    if pin(a)!=ap or pin(b)!=bp:return "held_scope"
    aa,bb=json.loads(a),json.loads(b)
    if {k:aa.get(k) for k in p["request_scope"]}!=p["request_scope"] or {k:bb.get(k) for k in p["review_scope"]}!=p["review_scope"]:return "held_scope"
    if aa["vector_digest"]!=v or bb["vector_digest"]!=v:return "held_stale"
    if a!=rq or b!=rv:return "held_scope"
    return "desk_match_only"
assert check(rq,pin(rq),rv,pin(rv))=="desk_match_only"
for a,b in [(receipt(p["request_scope"],stale),rv),(rq,receipt(p["review_scope"],stale)),(receipt(p["request_scope"],stale),receipt(p["review_scope"],stale))]:
    assert check(a,pin(a),b,pin(b))=="held_stale"
assert check(rv,pin(rv),rq,pin(rq))=="held_scope"
for field in ("role","purpose","candidate"):
    for key,idx in [("request_scope",0),("review_scope",1)]:
        bad=dict(p[key]);bad[field]="other";raw=receipt(bad,v)
        a,b=(raw,rv) if idx==0 else (rq,raw)
        assert check(a,pin(a),b,pin(b))=="held_scope"
assert check(rq+b" ",pin(rq+b" "),rv,pin(rv))=="held_scope"
print("R13: toy current role pair matches; stale/requester/reviewer and field swaps held, no authorization.")
