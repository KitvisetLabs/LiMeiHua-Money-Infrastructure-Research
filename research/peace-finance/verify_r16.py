from pathlib import Path
import json,hashlib
here=Path(__file__).parent
p=json.loads((here/"r16_notice_scope.json").read_text(encoding="utf-8"))
raw=(here/"r15_partial_vector.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_notice_sent"] is p["actual_release"] is p["actual_approval"] is p["empirical_peace_effect"] is None
def enc(x):return json.dumps(x,sort_keys=True,separators=(",",":")).encode()
def pin(x):return hashlib.sha256(x).hexdigest()
cases=json.loads(raw)["cases"]
def notice(c):return dict(p["scope"],case=c["id"],status=c["expected"],changes=c["change_notice"])
def check(c,b,h):
    e=enc(notice(c))
    return "desk_notice_match" if type(b) is bytes and b==e and h==pin(e) and pin(b)==h else "held"
for c in cases:
    n=notice(c);b=enc(n);assert check(c,b,pin(b))=="desk_notice_match"
    for k in n:
        bad=dict(n);bad[k]=["wrong"] if k=="changes" else "wrong"
        wrong=enc(bad);assert check(c,wrong,pin(b))==check(c,wrong,pin(wrong))=="held"
    assert check(c,b+b" ",pin(b+b" "))=="held"
b=enc(notice(cases[1]));assert check(cases[0],b,pin(b))=="held"
print("R16: six desk notice scopes reproduced, 84 wrong/repinned fields and cross-case held; none sent.")
