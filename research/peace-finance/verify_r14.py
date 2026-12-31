from pathlib import Path
import hashlib,json
p=json.loads(Path(__file__).with_name("r14_pre_post.json").read_text(encoding="utf-8"))
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
def enc(v):return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def pin(v):return hashlib.sha256(v).hexdigest()
v=pin(enc(p["expected"]));changed=pin(enc(p["changed"]));assert v!=changed
roles=("request-pre","reviewer-placeholder","request-post")
def rec(role,digest):return enc({"role":role,"purpose":"desk-review-only","vector":digest})
def check(raws,pins):
    if any(x is None for x in raws):return "held_unknown"
    if any(pin(r)!=q for r,q in zip(raws,pins)):return "held_scope"
    for role,raw in zip(roles,raws):
        z=json.loads(raw)
        if z["role"]!=role or z["purpose"]!="desk-review-only":return "held_scope"
        if z["vector"]!=v:return "held_changed"
        if raw!=rec(role,v):return "held_scope"
    return "desk_match_only"
for c in p["cases"]:
    rs=[rec(role,v if c[k]=="expected" else changed) if c[k] is not None else None for k,role in zip(("pre","review","post"),roles)]
    assert check(rs,[pin(r) if r is not None else None for r in rs])==c["expected"]
rs=[rec(r,v) for r in roles];rs[0],rs[1]=rs[1],rs[0]
assert check(rs,[pin(r) for r in rs])=="held_scope"
print("R14: six pre/post fictional revision cases, five held; role swap denied, no approval.")
