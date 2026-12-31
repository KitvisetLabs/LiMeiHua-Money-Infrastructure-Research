from pathlib import Path
import json,hashlib
p=json.loads(Path(__file__).with_name("r12_peer_vector.json").read_text(encoding="utf-8"))
assert p["actual_participants"]==0 and p["actual_finance"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def pin(x):return hashlib.sha256(x).hexdigest()
expected=p["expected_peers"];raw_expected=enc(expected);expected_pin=pin(raw_expected)
def check(rows,raw,digest):
    if [v[0] for v in rows]!=[v[0] for v in expected]:return "held_inventory"
    if rows!=expected:return "held_revision"
    if raw!=raw_expected or digest!=expected_pin or pin(raw)!=digest:return "held_scope"
    return "desk_match_only"
for c in p["cases"]:
    r=c["reviewed"];raw=enc(r);assert check(r,raw,pin(raw))==c["expected"]
    if r!=expected:assert check(r,raw,expected_pin).startswith("held")
assert check(expected,raw_expected+b" ",pin(raw_expected+b" "))=="held_scope"
print("R12: seven fictional peer vectors, six held, one desk-only; no release or finance.")
