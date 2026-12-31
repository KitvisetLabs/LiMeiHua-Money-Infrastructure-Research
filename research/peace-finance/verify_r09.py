from pathlib import Path
import hashlib,json
p=json.loads(Path(__file__).with_name("r09_role_pins.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def pin(x):return hashlib.sha256(x).hexdigest()
r,e=enc(p["request"]),enc(p["evidence"]);rp,ep=pin(r),pin(e)
def check(a,ap,b,bp):
    if type(a) is not bytes or type(b) is not bytes:return "held_scope"
    if a!=r or ap!=rp or pin(a)!=ap or b!=e or bp!=ep or pin(b)!=bp:return "held_scope"
    return "held_peer"
assert check(r,rp,e,ep)=="held_peer"
assert check(e,ep,r,rp)=="held_scope"
for key in ("candidate","purpose","revision","role"):
    for idx,src in enumerate((p["request"],p["evidence"])):
        c=dict(src);c[key]="different";raw=enc(c)
        if idx==0:
            assert check(raw,rp,e,ep)==check(raw,pin(raw),e,ep)=="held_scope"
        else:
            assert check(r,rp,raw,ep)==check(r,rp,raw,pin(raw))=="held_scope"
c=dict(p["evidence"]);c["decision"]=None;raw=enc(c)
assert check(r,rp,raw,pin(raw))=="held_scope"
print("R09: separate request/evidence scope and sixteen wrong/re-pinned field controls, zero release approvals.")
