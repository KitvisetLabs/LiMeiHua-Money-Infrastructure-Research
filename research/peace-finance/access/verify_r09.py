from pathlib import Path
import hashlib,json
here=Path(__file__).parent
p=json.loads((here/"r09_interval_comparisons.json").read_text(encoding="utf-8"))
raw=(here/"r08_unbounded.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
assert json.loads(raw)["rights_held"]==p["rights_held"]
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def check(c):
    a,b=c["a"],c["b"]
    if any(a[k]!=b[k] for k in ("n","scope","assumption")) or type(a["n"]) is not int or a["n"]<=0:return "held_scope"
    if any(s[k] is None for s in (a,b) for k in ("low","high")):return "held_unknown"
    if a["high"]<b["low"]:return "toy_a_lower_only"
    if b["high"]<a["low"]:return "toy_b_lower_only"
    return "held_overlap"
out=[check(c) for c in p["cases"]]
assert out==[c["expected"] for c in p["cases"]] and sum(x.startswith("held") for x in out)==6
print("ACCESS R09: seven fictional interval comparisons, six held, one conditional rank; no real provider ranking.")
