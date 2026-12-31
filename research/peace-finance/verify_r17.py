from pathlib import Path
import json,hashlib
here=Path(__file__).parent
p=json.loads((here/"r17_notice_provenance.json").read_text(encoding="utf-8"))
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
for c in (a,b):
    n=notice(c);raw=enc(n);assert check(c,raw,pin(raw))=="desk_match_only"
    for k in ("scope_blob","vector_blob","vector_digest","case"):
        bad=dict(n);bad[k]="different";r=enc(bad)
        assert check(c,r,pin(r))=="held"
raw=enc(notice(a));assert check(b,raw,pin(raw))=="held"
assert notice(a)["vector_digest"]!=notice(b)["vector_digest"]
print("R17: two local case-specific notices, eight re-pinned provenance controls and stale cross-case held; none sent.")
