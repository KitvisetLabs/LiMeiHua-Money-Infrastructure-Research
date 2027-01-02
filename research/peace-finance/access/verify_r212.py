from pathlib import Path
from fractions import Fraction as F
import json,hashlib
h=Path(__file__).parent
p=json.loads((h/"r212_decl_revision_receipt.json").read_text(encoding="utf-8"))
r=(h/"r211_evidence_decl_revision.json").read_bytes();assert hashlib.sha1(b"blob "+str(len(r)).encode()+b"\0"+r).hexdigest()==p["parent_fixture_blob"]
prior=json.loads(r)
assert prior["rights_held"]==p["rights_held"]==1
assert p["actual_people"]==0 and p["actual_finance"] is p["actual_access"] is p["actual_mean"] is p["empirical_peace_effect"] is None
def entry(role,values,revision):
    return {"role":role,"values":values,"revision":revision,"source":p["parent_fixture_blob"],"scope":"toy-target-10/common-exclusion-count"}
a=entry("fictional-evidence-a",[0,1],2);b=entry("fictional-evidence-b",[1,2],3)
def correlate(a,b):
    if not a or not b:return "held_missing"
    if [a["role"],b["role"]]!=["fictional-evidence-a","fictional-evidence-b"] or any(v["source"]!=p["parent_fixture_blob"] or v["scope"]!="toy-target-10/common-exclusion-count" for v in (a,b)):return "held_scope"
    if any(type(v["revision"]) is not int for v in (a,b)) or [a["revision"],b["revision"]]!=[2,3]:return "held_stale"
    if any(not v["values"] or any(type(c) is not int or not 0<=c<=2 for c in v["values"]) for v in (a,b)):return "held_invalid"
    cs=set(a["values"])&set(b["values"])
    if not cs:return "held_conflict"
    return F(min(3+c for c in cs),10),F(max(min(6,5+c) for c in cs),10)
def enc(record):return json.dumps(record,sort_keys=True,separators=(",",":")).encode()
def pin(record):return hashlib.sha256(enc(record)).hexdigest()
expected_a,expected_b=pin(a),pin(b)
def checked(a,b,pa,pb):
    if not a or not b:return "held_missing"
    if pin(a)!=pa or pin(b)!=pb or pa!=expected_a or pb!=expected_b:return "held_digest"
    return correlate(a,b)
def reference(role,revision,digest):
    return {"scope":"fictional-expected-role-revision","role":role,"revision":revision,"digest":digest,"source":p["parent_fixture_blob"]}
ra=reference(a["role"],2,expected_a);rb=reference(b["role"],3,expected_b)
rpa,rpb=pin(ra),pin(rb)
def scoped(a,b,ra,rb,pa,pb):
    if not ra or not rb:return "held_missing"
    if ra!=reference("fictional-evidence-a",2,expected_a) or rb!=reference("fictional-evidence-b",3,expected_b) or pin(ra)!=pa or pin(rb)!=pb or pa!=rpa or pb!=rpb:return "held_reference"
    if type(ra["revision"]) is not int or type(rb["revision"]) is not int:return "held_reference"
    return checked(a,b,ra["digest"],rb["digest"])
def declaration(ra_pin,rb_pin,source,revision):
    return {"scope":"fictional-independent-expected-revision-declaration","role":"fictional-declaration-desk","references":[ra_pin,rb_pin],"source":source,"revision":revision}
expected=declaration(rpa,rpb,p["parent_fixture_blob"],1);ed=pin(expected)
def declared(a,b,ra,rb,pa,pb,decl,dp):
    if decl is None:return "held_missing"
    if decl!=expected or type(decl["revision"]) is not int or dp!=ed or pin(decl)!=dp:return "held_declaration"
    return scoped(a,b,ra,rb,pa,pb)
def candidate_record(role,decl_digest,candidate_digests):
    return {"scope":"fictional-candidate-evidence-link","role":role,"decl_digest":decl_digest,"candidate_digests":candidate_digests,"source":p["parent_fixture_blob"]}
link=candidate_record("fictional-candidate-evidence-desk",ed,[expected_a,expected_b]);ld=pin(link)
def verify_link(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=link or pin(record)!=digest or digest!=ld:return "held_link"
    return declared(a,b,ra,rb,rpa,rpb,expected,ed)
def revision_crosscheck(a,b,revision_a,revision_b):
    if type(revision_a) is not int or type(revision_b) is not int or not a or not b:return "held_revision"
    if [revision_a,revision_b]!=[2,3] or [a["revision"],b["revision"]]!=[revision_a,revision_b]:return "held_revision"
    return verify_link(a,b,link,ld)
def snapshot_declaration(revisions,digests,source):
    return {"scope":"fictional-candidate-snapshot-revision","role":"fictional-snapshot-declaration-desk","revisions":revisions,"digests":digests,"source":source}
snap=snapshot_declaration([2,3],[expected_a,expected_b],p["parent_fixture_blob"]);sd=pin(snap)
def check_snapshot(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=snap or digest!=sd or pin(record)!=digest or any(type(n) is not int for n in record["revisions"]):return "held_snapshot"
    return revision_crosscheck(a,b,*record["revisions"])
def versioned_snapshot(version,digest):
    return {"scope":"fictional-versioned-candidate-snapshot","role":"fictional-snapshot-version-desk","version":1 if version==1 else version,"snapshot_digest":digest,"source":p["parent_fixture_blob"]}
sv=versioned_snapshot(1,sd);svp=pin(sv)
def check_versioned(a,b,versioned,digest,snap_ref,snap_pin):
    if versioned is None:return "held_missing"
    if type(versioned["version"]) is not int or versioned!=sv or digest!=svp or pin(versioned)!=digest:return "held_version"
    return check_snapshot(a,b,snap_ref,snap_pin)
def receipt_record(role,version_pin,snapshot_pin):
    return {"scope":"fictional-candidate-snapshot-receipt","role":role,"version_digest":version_pin,"snapshot_digest":snapshot_pin,"source":p["parent_fixture_blob"]}
receipt=receipt_record("fictional-snapshot-receipt-desk",svp,sd);rp=pin(receipt)
def received(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=receipt or digest!=rp or pin(record)!=digest:return "held_receipt"
    return check_versioned(a,b,sv,svp,snap,sd)
def receipt_revision(role,revision,digest):
    return {"scope":"fictional-snapshot-receipt-revision","role":role,"revision":revision,"receipt_digest":digest,"source":p["parent_fixture_blob"]}
rrev=receipt_revision("fictional-receipt-revision-desk",1,rp);rrp=pin(rrev)
def check_receipt_revision(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=rrev or digest!=rrp or pin(record)!=digest:return "held_revision"
    return received(a,b,receipt,rp)
def receipt_evidence_decl(role,receipt_digest,revision_digest):
    return {"scope":"fictional-snapshot-receipt-evidence-declaration","role":role,"receipt_digest":receipt_digest,"revision_digest":revision_digest,"source":p["parent_fixture_blob"]}
red=receipt_evidence_decl("fictional-receipt-evidence-desk",rp,rrp);redp=pin(red)
def checked_evidence(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=red or digest!=redp or pin(record)!=digest:return "held_evidence"
    return check_receipt_revision(a,b,rrev,rrp)
def evidence_revision(role,revision,digest):
    return {"scope":"fictional-receipt-declaration-revision","role":role,"revision":revision,"declaration_digest":digest,"source":p["parent_fixture_blob"]}
evrev=evidence_revision("fictional-receipt-declaration-revision-desk",1,redp);evp=pin(evrev)
def current_revision(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=evrev or digest!=evp or pin(record)!=digest:return "held_revision"
    return checked_evidence(a,b,red,redp)
assert current_revision(a,b,evrev,evp)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",0),("revision",2),("revision",True),("declaration_digest","wrong"),("source","wrong")):
    bad=dict(evrev);bad[k]=val;assert current_revision(a,b,bad,pin(bad))=="held_revision"
assert current_revision(a,b,None,evp)=="held_missing"
bad=dict(b);bad["values"]=[2];assert current_revision(a,bad,evrev,evp)=="held_digest"
print("ACCESS R38: expected receipt declaration revision1 and role/source, eight adverse controls.")

def receipt39(role,revision_pin,evidence_pin):
    return {"scope":"fictional-current-receipt-declaration-evidence-receipt","role":role,"revision_digest":revision_pin,"evidence_digest":evidence_pin,"source":p["parent_fixture_blob"]}
record39=receipt39("fictional-current-receipt-declaration-receipt-desk",evp,redp);pin39=pin(record39)
def check39(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record39 or digest!=pin39 or pin(record)!=digest:return "held_scope"
    return current_revision(a,b,evrev,evp)
assert check39(a,b,record39,pin39)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("evidence_digest","wrong"),("source","wrong")):
    bad39=dict(record39);bad39[k]=val;assert check39(a,b,bad39,pin(bad39))=="held_scope"
assert check39(a,b,None,pin39)=="held_missing"
bad39=dict(b);bad39["values"]=[2];assert check39(a,bad39,record39,pin39)=="held_digest"
print("ACCESS R39: independent receipt scope; six held controls.")

def revision40(role,revision,receipt_pin):
    return {"scope":"fictional-current-receipt-scope-revision","role":role,"revision":revision,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record40=revision40("fictional-receipt-scope-revision-desk",2,pin39);pin40=pin(record40)
def check40(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record40 or digest!=pin40 or pin(record)!=digest:return "held_revision"
    return check39(a,b,record39,pin39)
assert check40(a,b,record40,pin40)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("receipt_digest","wrong"),("source","wrong")):
    bad40=dict(record40);bad40[k]=val;assert check40(a,b,bad40,pin(bad40))=="held_revision"
assert check40(a,b,None,pin40)=="held_missing"
bad40=dict(b);bad40["values"]=[2];assert check40(a,bad40,record40,pin40)=="held_digest"
print("ACCESS R40: current receipt scope revision2; eight adverse controls held.")

def evidence41(role,revision_pin,receipt_pin):
    return {"scope":"fictional-receipt-scope-revision-evidence","role":role,"revision_digest":revision_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record41=evidence41("fictional-receipt-revision-evidence-desk",pin40,pin39);pin41=pin(record41)
def check41(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record41 or digest!=pin41 or pin(record)!=digest:return "held_evidence"
    return check40(a,b,record40,pin40)
assert check41(a,b,record41,pin41)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad41=dict(record41);bad41[k]=val;assert check41(a,b,bad41,pin(bad41))=="held_evidence"
assert check41(a,b,None,pin41)=="held_missing"
bad41=dict(b);bad41["values"]=[2];assert check41(a,bad41,record41,pin41)=="held_digest"
print("ACCESS R41: independent revision evidence scope; six controls held.")

def decl42(role,evidence_pin,revision_pin):
    return {"scope":"fictional-receipt-revision-evidence-declaration","role":role,"evidence_digest":evidence_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record42=decl42("fictional-receipt-revision-evidence-declaration-desk",pin41,pin40);pin42=pin(record42)
def check42(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record42 or digest!=pin42 or pin(record)!=digest:return "held_scope"
    return check41(a,b,record41,pin41)
assert check42(a,b,record42,pin42)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad42=dict(record42);bad42[k]=val;assert check42(a,b,bad42,pin(bad42))=="held_scope"
assert check42(a,b,None,pin42)=="held_missing"
bad42=dict(b);bad42["values"]=[2];assert check42(a,bad42,record42,pin42)=="held_digest"
print("ACCESS R42: independent evidence declaration; six holds.")

def revision43(role,revision,declaration_pin):
    return {"scope":"fictional-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":declaration_pin,"source":p["parent_fixture_blob"]}
record43=revision43("fictional-evidence-declaration-revision-desk",2,pin42);pin43=pin(record43)
def check43(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record43 or digest!=pin43 or pin(record)!=digest:return "held_revision"
    return check42(a,b,record42,pin42)
assert check43(a,b,record43,pin43)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad43=dict(record43);bad43[k]=val;assert check43(a,b,bad43,pin(bad43))=="held_revision"
assert check43(a,b,None,pin43)=="held_missing"
bad43=dict(b);bad43["values"]=[2];assert check43(a,bad43,record43,pin43)=="held_digest"
print("ACCESS R43: evidence declaration revision2; eight adverse controls.")

def receipt44(role,revision_pin,decl_pin):
    return {"scope":"fictional-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record44=receipt44("fictional-declaration-revision-receipt-desk",pin43,pin42);pin44=pin(record44)
def check44(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record44 or digest!=pin44 or pin(record)!=digest:return "held_scope"
    return check43(a,b,record43,pin43)
assert check44(a,b,record44,pin44)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad44=dict(record44);bad44[k]=val;assert check44(a,b,bad44,pin(bad44))=="held_scope"
assert check44(a,b,None,pin44)=="held_missing"
bad44=dict(b);bad44["values"]=[2];assert check44(a,bad44,record44,pin44)=="held_digest"
print("ACCESS R44: declaration revision receipt, six controls held.")

def evidence45(role,receipt_pin,revision_pin):
    return {"scope":"fictional-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record45=evidence45("fictional-revision-receipt-evidence-desk",pin44,pin43);pin45=pin(record45)
def check45(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record45 or digest!=pin45 or pin(record)!=digest:return "held_scope"
    return check44(a,b,record44,pin44)
assert check45(a,b,record45,pin45)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad45=dict(record45);bad45[k]=val;assert check45(a,b,bad45,pin(bad45))=="held_scope"
assert check45(a,b,None,pin45)=="held_missing"
bad45=dict(b);bad45["values"]=[2];assert check45(a,bad45,record45,pin45)=="held_digest"
print("ACCESS R45: independent revision receipt evidence; six holds.")

def decl46(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-revision-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record46=decl46("fictional-revision-receipt-evidence-declaration-desk",pin45,pin44);pin46=pin(record46)
def check46(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record46 or digest!=pin46 or pin(record)!=digest:return "held_scope"
    return check45(a,b,record45,pin45)
assert check46(a,b,record46,pin46)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad46=dict(record46);bad46[k]=val;assert check46(a,b,bad46,pin(bad46))=="held_scope"
assert check46(a,b,None,pin46)=="held_missing"
bad46=dict(b);bad46["values"]=[2];assert check46(a,bad46,record46,pin46)=="held_digest"
print("ACCESS R46: independent revision receipt evidence declaration; six holds.")

def rev47(role,revision,decl_pin):
    return {"scope":"fictional-revision-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record47=rev47("fictional-evidence-declaration-revision-desk",2,pin46);pin47=pin(record47)
def check47(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record47 or digest!=pin47 or pin(record)!=digest:return "held_revision"
    return check46(a,b,record46,pin46)
assert check47(a,b,record47,pin47)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad47=dict(record47);bad47[k]=val;assert check47(a,b,bad47,pin(bad47))=="held_revision"
assert check47(a,b,None,pin47)=="held_missing"
bad47=dict(b);bad47["values"]=[2];assert check47(a,bad47,record47,pin47)=="held_digest"
print("ACCESS R47: independent evidence declaration revision2, eight controls held.")

def receipt48(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record48=receipt48("fictional-evidence-declaration-revision-receipt-desk",pin47,pin46);pin48=pin(record48)
def check48(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record48 or digest!=pin48 or pin(record)!=digest:return "held_scope"
    return check47(a,b,record47,pin47)
assert check48(a,b,record48,pin48)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad48=dict(record48);bad48[k]=val;assert check48(a,b,bad48,pin(bad48))=="held_scope"
assert check48(a,b,None,pin48)=="held_missing"
bad48=dict(b);bad48["values"]=[2];assert check48(a,bad48,record48,pin48)=="held_digest"
print("ACCESS R48: independent evidence declaration revision receipt; six holds.")

def evidence49(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record49=evidence49("fictional-declaration-revision-receipt-evidence-desk",pin48,pin47);pin49=pin(record49)
def check49(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record49 or digest!=pin49 or pin(record)!=digest:return "held_scope"
    return check48(a,b,record48,pin48)
assert check49(a,b,record49,pin49)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad49=dict(record49);bad49[k]=val;assert check49(a,b,bad49,pin(bad49))=="held_scope"
assert check49(a,b,None,pin49)=="held_missing"
bad49=dict(b);bad49["values"]=[2];assert check49(a,bad49,record49,pin49)=="held_digest"
print("ACCESS R49: independent revision receipt evidence, six holds.")

def decl50(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-revision-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record50=decl50("fictional-revision-receipt-evidence-declaration-desk",pin49,pin48);pin50=pin(record50)
def check50(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record50 or digest!=pin50 or pin(record)!=digest:return "held_scope"
    return check49(a,b,record49,pin49)
assert check50(a,b,record50,pin50)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad50=dict(record50);bad50[k]=val;assert check50(a,b,bad50,pin(bad50))=="held_scope"
assert check50(a,b,None,pin50)=="held_missing"
bad50=dict(b);bad50["values"]=[2];assert check50(a,bad50,record50,pin50)=="held_digest"
print("ACCESS R50: independent receipt evidence declaration, six holds.")

def rev51(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record51=rev51("fictional-evidence-declaration-revision-desk",2,pin50);pin51=pin(record51)
def check51(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record51 or digest!=pin51 or pin(record)!=digest:return "held_revision"
    return check50(a,b,record50,pin50)
assert check51(a,b,record51,pin51)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad51=dict(record51);bad51[k]=val;assert check51(a,b,bad51,pin(bad51))=="held_revision"
assert check51(a,b,None,pin51)=="held_missing"
bad51=dict(b);bad51["values"]=[2];assert check51(a,bad51,record51,pin51)=="held_digest"
print("ACCESS R51: independent evidence declaration revision2, eight holds.")

def receipt52(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record52=receipt52("fictional-declaration-revision-receipt-desk",pin51,pin50);pin52=pin(record52)
def check52(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record52 or digest!=pin52 or pin(record)!=digest:return "held_scope"
    return check51(a,b,record51,pin51)
assert check52(a,b,record52,pin52)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad52=dict(record52);bad52[k]=val;assert check52(a,b,bad52,pin(bad52))=="held_scope"
assert check52(a,b,None,pin52)=="held_missing"
bad52=dict(b);bad52["values"]=[2];assert check52(a,bad52,record52,pin52)=="held_digest"
print("ACCESS R52: independent declaration revision receipt, six holds.")

def evidence53(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record53=evidence53("fictional-declaration-revision-receipt-evidence-desk",pin52,pin51);pin53=pin(record53)
def check53(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record53 or digest!=pin53 or pin(record)!=digest:return "held_scope"
    return check52(a,b,record52,pin52)
assert check53(a,b,record53,pin53)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad53=dict(record53);bad53[k]=val;assert check53(a,b,bad53,pin(bad53))=="held_scope"
assert check53(a,b,None,pin53)=="held_missing"
bad53=dict(b);bad53["values"]=[2];assert check53(a,bad53,record53,pin53)=="held_digest"
print("ACCESS R53: independent revision receipt evidence, six held.")

def decl54(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-revision-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record54=decl54("fictional-revision-receipt-evidence-declaration-desk",pin53,pin52);pin54=pin(record54)
def check54(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record54 or digest!=pin54 or pin(record)!=digest:return "held_scope"
    return check53(a,b,record53,pin53)
assert check54(a,b,record54,pin54)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad54=dict(record54);bad54[k]=val;assert check54(a,b,bad54,pin(bad54))=="held_scope"
assert check54(a,b,None,pin54)=="held_missing"
bad54=dict(b);bad54["values"]=[2];assert check54(a,bad54,record54,pin54)=="held_digest"
print("ACCESS R54: independent receipt evidence declaration, six holds.")

def rev55(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record55=rev55("fictional-evidence-declaration-revision-desk",2,pin54);pin55=pin(record55)
def check55(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record55 or digest!=pin55 or pin(record)!=digest:return "held_revision"
    return check54(a,b,record54,pin54)
assert check55(a,b,record55,pin55)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad55=dict(record55);bad55[k]=val;assert check55(a,b,bad55,pin(bad55))=="held_revision"
assert check55(a,b,None,pin55)=="held_missing"
bad55=dict(b);bad55["values"]=[2];assert check55(a,bad55,record55,pin55)=="held_digest"
print("ACCESS R55: independent declaration revision2, eight holds.")

def receipt56(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record56=receipt56("fictional-declaration-revision-receipt-desk",pin55,pin54);pin56=pin(record56)
def check56(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record56 or digest!=pin56 or pin(record)!=digest:return "held_scope"
    return check55(a,b,record55,pin55)
assert check56(a,b,record56,pin56)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad56=dict(record56);bad56[k]=val;assert check56(a,b,bad56,pin(bad56))=="held_scope"
assert check56(a,b,None,pin56)=="held_missing"
bad56=dict(b);bad56["values"]=[2];assert check56(a,bad56,record56,pin56)=="held_digest"
print("ACCESS R56: independent declaration revision receipt, six holds.")

def evidence57(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record57=evidence57("fictional-declaration-revision-receipt-evidence-desk",pin56,pin55);pin57=pin(record57)
def check57(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record57 or digest!=pin57 or pin(record)!=digest:return "held_scope"
    return check56(a,b,record56,pin56)
assert check57(a,b,record57,pin57)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad57=dict(record57);bad57[k]=val;assert check57(a,b,bad57,pin(bad57))=="held_scope"
assert check57(a,b,None,pin57)=="held_missing"
bad57=dict(b);bad57["values"]=[2];assert check57(a,bad57,record57,pin57)=="held_digest"
print("ACCESS R57: independent revision receipt evidence, six held.")

def decl58(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-revision-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record58=decl58("fictional-revision-receipt-evidence-declaration-desk",pin57,pin56);pin58=pin(record58)
def check58(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record58 or digest!=pin58 or pin(record)!=digest:return "held_scope"
    return check57(a,b,record57,pin57)
assert check58(a,b,record58,pin58)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad58=dict(record58);bad58[k]=val;assert check58(a,b,bad58,pin(bad58))=="held_scope"
assert check58(a,b,None,pin58)=="held_missing"
bad58=dict(b);bad58["values"]=[2];assert check58(a,bad58,record58,pin58)=="held_digest"
print("ACCESS R58: independent receipt evidence declaration, six held.")

def rev59(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record59=rev59("fictional-evidence-declaration-revision-desk",2,pin58);pin59=pin(record59)
def check59(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record59 or digest!=pin59 or pin(record)!=digest:return "held_revision"
    return check58(a,b,record58,pin58)
assert check59(a,b,record59,pin59)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad59=dict(record59);bad59[k]=val;assert check59(a,b,bad59,pin(bad59))=="held_revision"
assert check59(a,b,None,pin59)=="held_missing"
bad59=dict(b);bad59["values"]=[2];assert check59(a,bad59,record59,pin59)=="held_digest"
print("ACCESS R59: independent declaration revision2, eight held.")

def receipt60(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record60=receipt60("fictional-declaration-revision-receipt-desk",pin59,pin58);pin60=pin(record60)
def check60(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record60 or digest!=pin60 or pin(record)!=digest:return "held_scope"
    return check59(a,b,record59,pin59)
assert check60(a,b,record60,pin60)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad60=dict(record60);bad60[k]=val;assert check60(a,b,bad60,pin(bad60))=="held_scope"
assert check60(a,b,None,pin60)=="held_missing"
bad60=dict(b);bad60["values"]=[2];assert check60(a,bad60,record60,pin60)=="held_digest"
print("ACCESS R60: independent declaration revision receipt, six held.")

def evidence61(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record61=evidence61("fictional-declaration-revision-receipt-evidence-desk",pin60,pin59);pin61=pin(record61)
def check61(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record61 or digest!=pin61 or pin(record)!=digest:return "held_scope"
    return check60(a,b,record60,pin60)
assert check61(a,b,record61,pin61)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad61=dict(record61);bad61[k]=val;assert check61(a,b,bad61,pin(bad61))=="held_scope"
assert check61(a,b,None,pin61)=="held_missing"
bad61=dict(b);bad61["values"]=[2];assert check61(a,bad61,record61,pin61)=="held_digest"
print("ACCESS R61: independent declaration revision receipt evidence, six held.")

def decl62(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record62=decl62("fictional-receipt-evidence-declaration-desk",pin61,pin60);pin62=pin(record62)
def check62(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record62 or digest!=pin62 or pin(record)!=digest:return "held_scope"
    return check61(a,b,record61,pin61)
assert check62(a,b,record62,pin62)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad62=dict(record62);bad62[k]=val;assert check62(a,b,bad62,pin(bad62))=="held_scope"
assert check62(a,b,None,pin62)=="held_missing"
bad62=dict(b);bad62["values"]=[2];assert check62(a,bad62,record62,pin62)=="held_digest"
print("ACCESS R62: independent receipt evidence declaration, six held.")

def rev63(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record63=rev63("fictional-evidence-declaration-revision-desk",2,pin62);pin63=pin(record63)
def check63(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record63 or digest!=pin63 or pin(record)!=digest:return "held_revision"
    return check62(a,b,record62,pin62)
assert check63(a,b,record63,pin63)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad63=dict(record63);bad63[k]=val;assert check63(a,b,bad63,pin(bad63))=="held_revision"
assert check63(a,b,None,pin63)=="held_missing"
bad63=dict(b);bad63["values"]=[2];assert check63(a,bad63,record63,pin63)=="held_digest"
print("ACCESS R63: independent declaration revision2, eight held.")

def receipt64(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record64=receipt64("fictional-declaration-revision-receipt-desk",pin63,pin62);pin64=pin(record64)
def check64(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record64 or digest!=pin64 or pin(record)!=digest:return "held_scope"
    return check63(a,b,record63,pin63)
assert check64(a,b,record64,pin64)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad64=dict(record64);bad64[k]=val;assert check64(a,b,bad64,pin(bad64))=="held_scope"
assert check64(a,b,None,pin64)=="held_missing"
bad64=dict(b);bad64["values"]=[2];assert check64(a,bad64,record64,pin64)=="held_digest"
print("ACCESS R64: independent revision receipt, six held.")

def evidence65(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record65=evidence65("fictional-declaration-revision-receipt-evidence-desk",pin64,pin63);pin65=pin(record65)
def check65(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record65 or digest!=pin65 or pin(record)!=digest:return "held_scope"
    return check64(a,b,record64,pin64)
assert check65(a,b,record65,pin65)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad65=dict(record65);bad65[k]=val;assert check65(a,b,bad65,pin(bad65))=="held_scope"
assert check65(a,b,None,pin65)=="held_missing"
bad65=dict(b);bad65["values"]=[2];assert check65(a,bad65,record65,pin65)=="held_digest"
print("ACCESS R65: independent revision receipt evidence, six held.")

def decl66(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record66=decl66("fictional-receipt-evidence-declaration-desk",pin65,pin64);pin66=pin(record66)
def check66(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record66 or digest!=pin66 or pin(record)!=digest:return "held_scope"
    return check65(a,b,record65,pin65)
assert check66(a,b,record66,pin66)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad66=dict(record66);bad66[k]=val;assert check66(a,b,bad66,pin(bad66))=="held_scope"
assert check66(a,b,None,pin66)=="held_missing"
bad66=dict(b);bad66["values"]=[2];assert check66(a,bad66,record66,pin66)=="held_digest"
print("ACCESS R66: independent receipt evidence declaration, six held.")

def rev67(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record67=rev67("fictional-evidence-declaration-revision-desk",2,pin66);pin67=pin(record67)
def check67(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record67 or digest!=pin67 or pin(record)!=digest:return "held_revision"
    return check66(a,b,record66,pin66)
assert check67(a,b,record67,pin67)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad67=dict(record67);bad67[k]=val;assert check67(a,b,bad67,pin(bad67))=="held_revision"
assert check67(a,b,None,pin67)=="held_missing"
bad67=dict(b);bad67["values"]=[2];assert check67(a,bad67,record67,pin67)=="held_digest"
print("ACCESS R67: independent declaration revision2, eight held.")

def receipt68(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record68=receipt68("fictional-declaration-revision-receipt-desk",pin67,pin66);pin68=pin(record68)
def check68(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record68 or digest!=pin68 or pin(record)!=digest:return "held_scope"
    return check67(a,b,record67,pin67)
assert check68(a,b,record68,pin68)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad68=dict(record68);bad68[k]=val;assert check68(a,b,bad68,pin(bad68))=="held_scope"
assert check68(a,b,None,pin68)=="held_missing"
bad68=dict(b);bad68["values"]=[2];assert check68(a,bad68,record68,pin68)=="held_digest"
print("ACCESS R68: independent revision receipt, six held.")

def evidence69(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record69=evidence69("fictional-declaration-revision-receipt-evidence-desk",pin68,pin67);pin69=pin(record69)
def check69(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record69 or digest!=pin69 or pin(record)!=digest:return "held_scope"
    return check68(a,b,record68,pin68)
assert check69(a,b,record69,pin69)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad69=dict(record69);bad69[k]=val;assert check69(a,b,bad69,pin(bad69))=="held_scope"
assert check69(a,b,None,pin69)=="held_missing"
bad69=dict(b);bad69["values"]=[2];assert check69(a,bad69,record69,pin69)=="held_digest"
print("ACCESS R69: independent revision receipt evidence, six held.")

def decl70(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record70=decl70("fictional-receipt-evidence-declaration-desk",pin69,pin68);pin70=pin(record70)
def check70(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record70 or digest!=pin70 or pin(record)!=digest:return "held_scope"
    return check69(a,b,record69,pin69)
assert check70(a,b,record70,pin70)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad70=dict(record70);bad70[k]=val;assert check70(a,b,bad70,pin(bad70))=="held_scope"
assert check70(a,b,None,pin70)=="held_missing"
bad70=dict(b);bad70["values"]=[2];assert check70(a,bad70,record70,pin70)=="held_digest"
print("ACCESS R70: independent receipt evidence declaration, six held.")

def rev71(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record71=rev71("fictional-evidence-declaration-revision-desk",2,pin70);pin71=pin(record71)
def check71(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record71 or digest!=pin71 or pin(record)!=digest:return "held_revision"
    return check70(a,b,record70,pin70)
assert check71(a,b,record71,pin71)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad71=dict(record71);bad71[k]=val;assert check71(a,b,bad71,pin(bad71))=="held_revision"
assert check71(a,b,None,pin71)=="held_missing"
bad71=dict(b);bad71["values"]=[2];assert check71(a,bad71,record71,pin71)=="held_digest"
print("ACCESS R71: independent declaration revision2, eight held.")

def receipt72(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record72=receipt72("fictional-declaration-revision-receipt-desk",pin71,pin70);pin72=pin(record72)
def check72(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record72 or digest!=pin72 or pin(record)!=digest:return "held_scope"
    return check71(a,b,record71,pin71)
assert check72(a,b,record72,pin72)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad72=dict(record72);bad72[k]=val;assert check72(a,b,bad72,pin(bad72))=="held_scope"
assert check72(a,b,None,pin72)=="held_missing"
bad72=dict(b);bad72["values"]=[2];assert check72(a,bad72,record72,pin72)=="held_digest"
print("ACCESS R72: independent revision receipt, six held.")

def evidence73(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record73=evidence73("fictional-declaration-revision-receipt-evidence-desk",pin72,pin71);pin73=pin(record73)
def check73(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record73 or digest!=pin73 or pin(record)!=digest:return "held_scope"
    return check72(a,b,record72,pin72)
assert check73(a,b,record73,pin73)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad73=dict(record73);bad73[k]=val;assert check73(a,b,bad73,pin(bad73))=="held_scope"
assert check73(a,b,None,pin73)=="held_missing"
bad73=dict(b);bad73["values"]=[2];assert check73(a,bad73,record73,pin73)=="held_digest"
print("ACCESS R73: independent revision receipt evidence, six held.")

def decl74(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record74=decl74("fictional-receipt-evidence-declaration-desk",pin73,pin72);pin74=pin(record74)
def check74(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record74 or digest!=pin74 or pin(record)!=digest:return "held_scope"
    return check73(a,b,record73,pin73)
assert check74(a,b,record74,pin74)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad74=dict(record74);bad74[k]=val;assert check74(a,b,bad74,pin(bad74))=="held_scope"
assert check74(a,b,None,pin74)=="held_missing"
bad74=dict(b);bad74["values"]=[2];assert check74(a,bad74,record74,pin74)=="held_digest"
print("ACCESS R74: independent receipt evidence declaration, six held.")

def rev75(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record75=rev75("fictional-evidence-declaration-revision-desk",2,pin74);pin75=pin(record75)
def check75(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record75 or digest!=pin75 or pin(record)!=digest:return "held_revision"
    return check74(a,b,record74,pin74)
assert check75(a,b,record75,pin75)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad75=dict(record75);bad75[k]=val;assert check75(a,b,bad75,pin(bad75))=="held_revision"
assert check75(a,b,None,pin75)=="held_missing"
bad75=dict(b);bad75["values"]=[2];assert check75(a,bad75,record75,pin75)=="held_digest"
print("ACCESS R75: independent declaration revision2, eight held.")

def receipt76(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record76=receipt76("fictional-declaration-revision-receipt-desk",pin75,pin74);pin76=pin(record76)
def check76(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record76 or digest!=pin76 or pin(record)!=digest:return "held_scope"
    return check75(a,b,record75,pin75)
assert check76(a,b,record76,pin76)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad76=dict(record76);bad76[k]=val;assert check76(a,b,bad76,pin(bad76))=="held_scope"
assert check76(a,b,None,pin76)=="held_missing"
bad76=dict(b);bad76["values"]=[2];assert check76(a,bad76,record76,pin76)=="held_digest"
print("ACCESS R76: independent revision receipt, six held.")

def evidence77(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record77=evidence77("fictional-declaration-revision-receipt-evidence-desk",pin76,pin75);pin77=pin(record77)
def check77(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record77 or digest!=pin77 or pin(record)!=digest:return "held_scope"
    return check76(a,b,record76,pin76)
assert check77(a,b,record77,pin77)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad77=dict(record77);bad77[k]=val;assert check77(a,b,bad77,pin(bad77))=="held_scope"
assert check77(a,b,None,pin77)=="held_missing"
bad77=dict(b);bad77["values"]=[2];assert check77(a,bad77,record77,pin77)=="held_digest"
print("ACCESS R77: independent revision receipt evidence, six held.")

def decl78(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record78=decl78("fictional-receipt-evidence-declaration-desk",pin77,pin76);pin78=pin(record78)
def check78(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record78 or digest!=pin78 or pin(record)!=digest:return "held_scope"
    return check77(a,b,record77,pin77)
assert check78(a,b,record78,pin78)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad78=dict(record78);bad78[k]=val;assert check78(a,b,bad78,pin(bad78))=="held_scope"
assert check78(a,b,None,pin78)=="held_missing"
bad78=dict(b);bad78["values"]=[2];assert check78(a,bad78,record78,pin78)=="held_digest"
print("ACCESS R78: independent evidence declaration, six held.")

def rev79(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record79=rev79("fictional-evidence-declaration-revision-desk",2,pin78);pin79=pin(record79)
def check79(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record79 or digest!=pin79 or pin(record)!=digest:return "held_revision"
    return check78(a,b,record78,pin78)
assert check79(a,b,record79,pin79)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad79=dict(record79);bad79[k]=val;assert check79(a,b,bad79,pin(bad79))=="held_revision"
assert check79(a,b,None,pin79)=="held_missing"
bad79=dict(b);bad79["values"]=[2];assert check79(a,bad79,record79,pin79)=="held_digest"
print("ACCESS R79: independent declaration revision2, eight held.")

def receipt80(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record80=receipt80("fictional-declaration-revision-receipt-desk",pin79,pin78);pin80=pin(record80)
def check80(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record80 or digest!=pin80 or pin(record)!=digest:return "held_scope"
    return check79(a,b,record79,pin79)
assert check80(a,b,record80,pin80)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad80=dict(record80);bad80[k]=val;assert check80(a,b,bad80,pin(bad80))=="held_scope"
assert check80(a,b,None,pin80)=="held_missing"
bad80=dict(b);bad80["values"]=[2];assert check80(a,bad80,record80,pin80)=="held_digest"
print("ACCESS R80: independent revision receipt, six held.")

def evidence81(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record81=evidence81("fictional-declaration-revision-receipt-evidence-desk",pin80,pin79);pin81=pin(record81)
def check81(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record81 or digest!=pin81 or pin(record)!=digest:return "held_scope"
    return check80(a,b,record80,pin80)
assert check81(a,b,record81,pin81)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad81=dict(record81);bad81[k]=val;assert check81(a,b,bad81,pin(bad81))=="held_scope"
assert check81(a,b,None,pin81)=="held_missing"
bad81=dict(b);bad81["values"]=[2];assert check81(a,bad81,record81,pin81)=="held_digest"
print("ACCESS R81: independent revision receipt evidence, six held.")

def decl82(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record82=decl82("fictional-receipt-evidence-declaration-desk",pin81,pin80);pin82=pin(record82)
def check82(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record82 or digest!=pin82 or pin(record)!=digest:return "held_scope"
    return check81(a,b,record81,pin81)
assert check82(a,b,record82,pin82)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad82=dict(record82);bad82[k]=val;assert check82(a,b,bad82,pin(bad82))=="held_scope"
assert check82(a,b,None,pin82)=="held_missing"
bad82=dict(b);bad82["values"]=[2];assert check82(a,bad82,record82,pin82)=="held_digest"
print("ACCESS R82: independent evidence declaration, six held.")

def rev83(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record83=rev83("fictional-evidence-declaration-revision-desk",2,pin82);pin83=pin(record83)
def check83(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record83 or digest!=pin83 or pin(record)!=digest:return "held_revision"
    return check82(a,b,record82,pin82)
assert check83(a,b,record83,pin83)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad83=dict(record83);bad83[k]=val;assert check83(a,b,bad83,pin(bad83))=="held_revision"
assert check83(a,b,None,pin83)=="held_missing"
bad83=dict(b);bad83["values"]=[2];assert check83(a,bad83,record83,pin83)=="held_digest"
print("ACCESS R83: independent declaration revision2, eight held.")

def receipt84(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record84=receipt84("fictional-declaration-revision-receipt-desk",pin83,pin82);pin84=pin(record84)
def check84(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record84 or digest!=pin84 or pin(record)!=digest:return "held_scope"
    return check83(a,b,record83,pin83)
assert check84(a,b,record84,pin84)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad84=dict(record84);bad84[k]=val;assert check84(a,b,bad84,pin(bad84))=="held_scope"
assert check84(a,b,None,pin84)=="held_missing"
bad84=dict(b);bad84["values"]=[2];assert check84(a,bad84,record84,pin84)=="held_digest"
print("ACCESS R84: independent revision receipt, six held.")

def evidence85(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record85=evidence85("fictional-declaration-revision-receipt-evidence-desk",pin84,pin83);pin85=pin(record85)
def check85(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record85 or digest!=pin85 or pin(record)!=digest:return "held_scope"
    return check84(a,b,record84,pin84)
assert check85(a,b,record85,pin85)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad85=dict(record85);bad85[k]=val;assert check85(a,b,bad85,pin(bad85))=="held_scope"
assert check85(a,b,None,pin85)=="held_missing"
bad85=dict(b);bad85["values"]=[2];assert check85(a,bad85,record85,pin85)=="held_digest"
print("ACCESS R85: independent revision receipt evidence, six held.")

def decl86(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record86=decl86("fictional-receipt-evidence-declaration-desk",pin85,pin84);pin86=pin(record86)
def check86(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record86 or digest!=pin86 or pin(record)!=digest:return "held_scope"
    return check85(a,b,record85,pin85)
assert check86(a,b,record86,pin86)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad86=dict(record86);bad86[k]=val;assert check86(a,b,bad86,pin(bad86))=="held_scope"
assert check86(a,b,None,pin86)=="held_missing"
bad86=dict(b);bad86["values"]=[2];assert check86(a,bad86,record86,pin86)=="held_digest"
print("ACCESS R86: independent evidence declaration, six held.")

def rev87(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record87=rev87("fictional-evidence-declaration-revision-desk",2,pin86);pin87=pin(record87)
def check87(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record87 or digest!=pin87 or pin(record)!=digest:return "held_revision"
    return check86(a,b,record86,pin86)
assert check87(a,b,record87,pin87)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad87=dict(record87);bad87[k]=val;assert check87(a,b,bad87,pin(bad87))=="held_revision"
assert check87(a,b,None,pin87)=="held_missing"
bad87=dict(b);bad87["values"]=[2];assert check87(a,bad87,record87,pin87)=="held_digest"
print("ACCESS R87: independent declaration revision2, eight held.")

def receipt88(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record88=receipt88("fictional-declaration-revision-receipt-desk",pin87,pin86);pin88=pin(record88)
def check88(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record88 or digest!=pin88 or pin(record)!=digest:return "held_scope"
    return check87(a,b,record87,pin87)
assert check88(a,b,record88,pin88)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad88=dict(record88);bad88[k]=val;assert check88(a,b,bad88,pin(bad88))=="held_scope"
assert check88(a,b,None,pin88)=="held_missing"
bad88=dict(b);bad88["values"]=[2];assert check88(a,bad88,record88,pin88)=="held_digest"
print("ACCESS R88: independent revision receipt, six held.")

def evidence89(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record89=evidence89("fictional-declaration-revision-receipt-evidence-desk",pin88,pin87);pin89=pin(record89)
def check89(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record89 or digest!=pin89 or pin(record)!=digest:return "held_scope"
    return check88(a,b,record88,pin88)
assert check89(a,b,record89,pin89)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad89=dict(record89);bad89[k]=val;assert check89(a,b,bad89,pin(bad89))=="held_scope"
assert check89(a,b,None,pin89)=="held_missing"
bad89=dict(b);bad89["values"]=[2];assert check89(a,bad89,record89,pin89)=="held_digest"
print("ACCESS R89: independent revision receipt evidence, six held.")

def decl90(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record90=decl90("fictional-receipt-evidence-declaration-desk",pin89,pin88);pin90=pin(record90)
def check90(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record90 or digest!=pin90 or pin(record)!=digest:return "held_scope"
    return check89(a,b,record89,pin89)
assert check90(a,b,record90,pin90)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad90=dict(record90);bad90[k]=val;assert check90(a,b,bad90,pin(bad90))=="held_scope"
assert check90(a,b,None,pin90)=="held_missing"
bad90=dict(b);bad90["values"]=[2];assert check90(a,bad90,record90,pin90)=="held_digest"
print("ACCESS R90: independent evidence declaration, six held.")

def rev91(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record91=rev91("fictional-evidence-declaration-revision-desk",2,pin90);pin91=pin(record91)
def check91(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record91 or digest!=pin91 or pin(record)!=digest:return "held_revision"
    return check90(a,b,record90,pin90)
assert check91(a,b,record91,pin91)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad91=dict(record91);bad91[k]=val;assert check91(a,b,bad91,pin(bad91))=="held_revision"
assert check91(a,b,None,pin91)=="held_missing"
bad91=dict(b);bad91["values"]=[2];assert check91(a,bad91,record91,pin91)=="held_digest"
print("ACCESS R91: eight held.")

def receipt92(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record92=receipt92("fictional-declaration-revision-receipt-desk",pin91,pin90);pin92=pin(record92)
def check92(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record92 or digest!=pin92 or pin(record)!=digest:return "held_scope"
    return check91(a,b,record91,pin91)
assert check92(a,b,record92,pin92)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad92=dict(record92);bad92[k]=val;assert check92(a,b,bad92,pin(bad92))=="held_scope"
assert check92(a,b,None,pin92)=="held_missing"
bad92=dict(b);bad92["values"]=[2];assert check92(a,bad92,record92,pin92)=="held_digest"
print("ACCESS R92: six held.")

def evidence93(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record93=evidence93("fictional-declaration-revision-receipt-evidence-desk",pin92,pin91);pin93=pin(record93)
def check93(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record93 or digest!=pin93 or pin(record)!=digest:return "held_scope"
    return check92(a,b,record92,pin92)
assert check93(a,b,record93,pin93)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad93=dict(record93);bad93[k]=val;assert check93(a,b,bad93,pin(bad93))=="held_scope"
assert check93(a,b,None,pin93)=="held_missing"
bad93=dict(b);bad93["values"]=[2];assert check93(a,bad93,record93,pin93)=="held_digest"
print("ACCESS R93: six held.")

def decl94(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record94=decl94("fictional-receipt-evidence-declaration-desk",pin93,pin92);pin94=pin(record94)
def check94(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record94 or digest!=pin94 or pin(record)!=digest:return "held_scope"
    return check93(a,b,record93,pin93)
assert check94(a,b,record94,pin94)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad94=dict(record94);bad94[k]=val;assert check94(a,b,bad94,pin(bad94))=="held_scope"
assert check94(a,b,None,pin94)=="held_missing"
bad94=dict(b);bad94["values"]=[2];assert check94(a,bad94,record94,pin94)=="held_digest"
print("ACCESS R94: six held.")

def rev95(role,revision,decl_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration-revision","role":role,"revision":revision,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record95=rev95("fictional-evidence-declaration-revision-desk",2,pin94);pin95=pin(record95)
def check95(a,b,record,digest):
    if record is None:return "held_missing"
    if type(record["revision"]) is not int or record!=record95 or digest!=pin95 or pin(record)!=digest:return "held_revision"
    return check94(a,b,record94,pin94)
assert check95(a,b,record95,pin95)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision",1),("revision",True),("revision",3),("declaration_digest","wrong"),("source","wrong")):
    bad95=dict(record95);bad95[k]=val;assert check95(a,b,bad95,pin(bad95))=="held_revision"
assert check95(a,b,None,pin95)=="held_missing"
bad95=dict(b);bad95["values"]=[2];assert check95(a,bad95,record95,pin95)=="held_digest"
print("ACCESS R95: eight held.")

def receipt96(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"declaration_digest":decl_pin,"source":p["parent_fixture_blob"]}
record96=receipt96("fictional-declaration-revision-receipt-desk",pin95,pin94);pin96=pin(record96)
def check96(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record96 or digest!=pin96 or pin(record)!=digest:return "held_scope"
    return check95(a,b,record95,pin95)
assert check96(a,b,record96,pin96)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("declaration_digest","wrong"),("source","wrong")):
    bad96=dict(record96);bad96[k]=val;assert check96(a,b,bad96,pin(bad96))=="held_scope"
assert check96(a,b,None,pin96)=="held_missing"
bad96=dict(b);bad96["values"]=[2];assert check96(a,bad96,record96,pin96)=="held_digest"
print("ACCESS R96: six held.")

def evidence97(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record97=evidence97("fictional-declaration-revision-receipt-evidence-desk",pin96,pin95);pin97=pin(record97)
def check97(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record97 or digest!=pin97 or pin(record)!=digest:return "held_scope"
    return check96(a,b,record96,pin96)
assert check97(a,b,record97,pin97)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad97=dict(record97);bad97[k]=val;assert check97(a,b,bad97,pin(bad97))=="held_scope"
assert check97(a,b,None,pin97)=="held_missing"
bad97=dict(b);bad97["values"]=[2];assert check97(a,bad97,record97,pin97)=="held_digest"
print("ACCESS R97: six held.")

def decl98(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record98=decl98("fictional-receipt-evidence-declaration-desk",pin97,pin96);pin98=pin(record98)
def check98(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record98 or digest!=pin98 or pin(record)!=digest:return "held_scope"
    return check97(a,b,record97,pin97)
assert check98(a,b,record98,pin98)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad98=dict(record98);bad98[k]=val;assert check98(a,b,bad98,pin(bad98))=="held_scope"
assert check98(a,b,None,pin98)=="held_missing"
bad98=dict(b);bad98["values"]=[2];assert check98(a,bad98,record98,pin98)=="held_digest"
print("ACCESS R98: six held.")

def revision99(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record99=revision99("fictional-evidence-declaration-revision-desk",pin98,8);pin99=pin(record99)
def check99(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record99 or digest!=pin99 or pin(record)!=digest:return "held_scope"
    return check98(a,b,record98,pin98)
assert check99(a,b,record99,pin99)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",7),("revision",True),("source","wrong")):
    bad99=dict(record99);bad99[k]=val;assert check99(a,b,bad99,pin(bad99))=="held_scope"
assert check99(a,b,None,pin99)=="held_missing"
bad99=dict(b);bad99["values"]=[2];assert check99(a,bad99,record99,pin99)=="held_digest"
print("ACCESS R99: seven held.")

def receipt100(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record100=receipt100("fictional-evidence-declaration-revision-receipt-desk",pin99,pin98);pin100=pin(record100)
def check100(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record100 or digest!=pin100 or pin(record)!=digest:return "held_scope"
    return check99(a,b,record99,pin99)
assert check100(a,b,record100,pin100)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad100=dict(record100);bad100[k]=val;assert check100(a,b,bad100,pin(bad100))=="held_scope"
assert check100(a,b,None,pin100)=="held_missing"
bad100=dict(b);bad100["values"]=[2];assert check100(a,bad100,record100,pin100)=="held_digest"
print("ACCESS R100: six held.")

def evidence101(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record101=evidence101("fictional-declaration-revision-receipt-evidence-desk",pin100,pin99);pin101=pin(record101)
def check101(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record101 or digest!=pin101 or pin(record)!=digest:return "held_scope"
    return check100(a,b,record100,pin100)
assert check101(a,b,record101,pin101)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad101=dict(record101);bad101[k]=val;assert check101(a,b,bad101,pin(bad101))=="held_scope"
assert check101(a,b,None,pin101)=="held_missing"
bad101=dict(b);bad101["values"]=[2];assert check101(a,bad101,record101,pin101)=="held_digest"
print("ACCESS R101: six held.")

def decl102(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record102=decl102("fictional-receipt-evidence-declaration-desk",pin101,pin100);pin102=pin(record102)
def check102(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record102 or digest!=pin102 or pin(record)!=digest:return "held_scope"
    return check101(a,b,record101,pin101)
assert check102(a,b,record102,pin102)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad102=dict(record102);bad102[k]=val;assert check102(a,b,bad102,pin(bad102))=="held_scope"
assert check102(a,b,None,pin102)=="held_missing"
bad102=dict(b);bad102["values"]=[2];assert check102(a,bad102,record102,pin102)=="held_digest"
print("ACCESS R102: six held.")

def revision103(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record103=revision103("fictional-evidence-declaration-revision-desk",pin102,9);pin103=pin(record103)
def check103(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record103 or digest!=pin103 or pin(record)!=digest:return "held_scope"
    return check102(a,b,record102,pin102)
assert check103(a,b,record103,pin103)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",8),("revision",True),("source","wrong")):
    bad103=dict(record103);bad103[k]=val;assert check103(a,b,bad103,pin(bad103))=="held_scope"
assert check103(a,b,None,pin103)=="held_missing"
bad103=dict(b);bad103["values"]=[2];assert check103(a,bad103,record103,pin103)=="held_digest"
print("ACCESS R103: seven held.")

def receipt104(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record104=receipt104("fictional-evidence-declaration-revision-receipt-desk",pin103,pin102);pin104=pin(record104)
def check104(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record104 or digest!=pin104 or pin(record)!=digest:return "held_scope"
    return check103(a,b,record103,pin103)
assert check104(a,b,record104,pin104)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad104=dict(record104);bad104[k]=val;assert check104(a,b,bad104,pin(bad104))=="held_scope"
assert check104(a,b,None,pin104)=="held_missing"
bad104=dict(b);bad104["values"]=[2];assert check104(a,bad104,record104,pin104)=="held_digest"
print("ACCESS R104: six held.")

def evidence105(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record105=evidence105("fictional-declaration-revision-receipt-evidence-desk",pin104,pin103);pin105=pin(record105)
def check105(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record105 or digest!=pin105 or pin(record)!=digest:return "held_scope"
    return check104(a,b,record104,pin104)
assert check105(a,b,record105,pin105)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad105=dict(record105);bad105[k]=val;assert check105(a,b,bad105,pin(bad105))=="held_scope"
assert check105(a,b,None,pin105)=="held_missing"
bad105=dict(b);bad105["values"]=[2];assert check105(a,bad105,record105,pin105)=="held_digest"
print("ACCESS R105: six held.")

def decl106(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record106=decl106("fictional-receipt-evidence-declaration-desk",pin105,pin104);pin106=pin(record106)
def check106(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record106 or digest!=pin106 or pin(record)!=digest:return "held_scope"
    return check105(a,b,record105,pin105)
assert check106(a,b,record106,pin106)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad106=dict(record106);bad106[k]=val;assert check106(a,b,bad106,pin(bad106))=="held_scope"
assert check106(a,b,None,pin106)=="held_missing"
bad106=dict(b);bad106["values"]=[2];assert check106(a,bad106,record106,pin106)=="held_digest"
print("ACCESS R106: six held.")

def revision107(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record107=revision107("fictional-evidence-declaration-revision-desk",pin106,10);pin107=pin(record107)
def check107(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record107 or digest!=pin107 or pin(record)!=digest:return "held_scope"
    return check106(a,b,record106,pin106)
assert check107(a,b,record107,pin107)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",9),("revision",True),("source","wrong")):
    bad107=dict(record107);bad107[k]=val;assert check107(a,b,bad107,pin(bad107))=="held_scope"
assert check107(a,b,None,pin107)=="held_missing"
bad107=dict(b);bad107["values"]=[2];assert check107(a,bad107,record107,pin107)=="held_digest"
print("ACCESS R107: seven held.")

def receipt108(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record108=receipt108("fictional-evidence-declaration-revision-receipt-desk",pin107,pin106);pin108=pin(record108)
def check108(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record108 or digest!=pin108 or pin(record)!=digest:return "held_scope"
    return check107(a,b,record107,pin107)
assert check108(a,b,record108,pin108)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad108=dict(record108);bad108[k]=val;assert check108(a,b,bad108,pin(bad108))=="held_scope"
assert check108(a,b,None,pin108)=="held_missing"
bad108=dict(b);bad108["values"]=[2];assert check108(a,bad108,record108,pin108)=="held_digest"
print("ACCESS R108: six held.")

def evidence109(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record109=evidence109("fictional-declaration-revision-receipt-evidence-desk",pin108,pin107);pin109=pin(record109)
def check109(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record109 or digest!=pin109 or pin(record)!=digest:return "held_scope"
    return check108(a,b,record108,pin108)
assert check109(a,b,record109,pin109)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad109=dict(record109);bad109[k]=val;assert check109(a,b,bad109,pin(bad109))=="held_scope"
assert check109(a,b,None,pin109)=="held_missing"
bad109=dict(b);bad109["values"]=[2];assert check109(a,bad109,record109,pin109)=="held_digest"
print("ACCESS R109: six held.")

def decl110(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record110=decl110("fictional-receipt-evidence-declaration-desk",pin109,pin108);pin110=pin(record110)
def check110(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record110 or digest!=pin110 or pin(record)!=digest:return "held_scope"
    return check109(a,b,record109,pin109)
assert check110(a,b,record110,pin110)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad110=dict(record110);bad110[k]=val;assert check110(a,b,bad110,pin(bad110))=="held_scope"
assert check110(a,b,None,pin110)=="held_missing"
bad110=dict(b);bad110["values"]=[2];assert check110(a,bad110,record110,pin110)=="held_digest"
print("ACCESS R110: six held.")

def revision111(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record111=revision111("fictional-evidence-declaration-revision-desk",pin110,11);pin111=pin(record111)
def check111(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record111 or digest!=pin111 or pin(record)!=digest:return "held_scope"
    return check110(a,b,record110,pin110)
assert check111(a,b,record111,pin111)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",10),("revision",True),("source","wrong")):
    bad111=dict(record111);bad111[k]=val;assert check111(a,b,bad111,pin(bad111))=="held_scope"
assert check111(a,b,None,pin111)=="held_missing"
bad111=dict(b);bad111["values"]=[2];assert check111(a,bad111,record111,pin111)=="held_digest"
print("ACCESS R111: seven held.")

def receipt112(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record112=receipt112("fictional-evidence-declaration-revision-receipt-desk",pin111,pin110);pin112=pin(record112)
def check112(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record112 or digest!=pin112 or pin(record)!=digest:return "held_scope"
    return check111(a,b,record111,pin111)
assert check112(a,b,record112,pin112)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad112=dict(record112);bad112[k]=val;assert check112(a,b,bad112,pin(bad112))=="held_scope"
assert check112(a,b,None,pin112)=="held_missing"
bad112=dict(b);bad112["values"]=[2];assert check112(a,bad112,record112,pin112)=="held_digest"
print("ACCESS R112: six held.")

def evidence113(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record113=evidence113("fictional-declaration-revision-receipt-evidence-desk",pin112,pin111);pin113=pin(record113)
def check113(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record113 or digest!=pin113 or pin(record)!=digest:return "held_scope"
    return check112(a,b,record112,pin112)
assert check113(a,b,record113,pin113)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad113=dict(record113);bad113[k]=val;assert check113(a,b,bad113,pin(bad113))=="held_scope"
assert check113(a,b,None,pin113)=="held_missing"
bad113=dict(b);bad113["values"]=[2];assert check113(a,bad113,record113,pin113)=="held_digest"
print("ACCESS R113: six held.")

def decl114(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record114=decl114("fictional-receipt-evidence-declaration-desk",pin113,pin112);pin114=pin(record114)
def check114(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record114 or digest!=pin114 or pin(record)!=digest:return "held_scope"
    return check113(a,b,record113,pin113)
assert check114(a,b,record114,pin114)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad114=dict(record114);bad114[k]=val;assert check114(a,b,bad114,pin(bad114))=="held_scope"
assert check114(a,b,None,pin114)=="held_missing"
bad114=dict(b);bad114["values"]=[2];assert check114(a,bad114,record114,pin114)=="held_digest"
print("ACCESS R114: six held.")

def revision115(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record115=revision115("fictional-evidence-declaration-revision-desk",pin114,12);pin115=pin(record115)
def check115(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record115 or digest!=pin115 or pin(record)!=digest:return "held_scope"
    return check114(a,b,record114,pin114)
assert check115(a,b,record115,pin115)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",11),("revision",True),("source","wrong")):
    bad115=dict(record115);bad115[k]=val;assert check115(a,b,bad115,pin(bad115))=="held_scope"
assert check115(a,b,None,pin115)=="held_missing"
bad115=dict(b);bad115["values"]=[2];assert check115(a,bad115,record115,pin115)=="held_digest"
print("ACCESS R115: seven held.")

def receipt116(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record116=receipt116("fictional-evidence-declaration-revision-receipt-desk",pin115,pin114);pin116=pin(record116)
def check116(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record116 or digest!=pin116 or pin(record)!=digest:return "held_scope"
    return check115(a,b,record115,pin115)
assert check116(a,b,record116,pin116)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad116=dict(record116);bad116[k]=val;assert check116(a,b,bad116,pin(bad116))=="held_scope"
assert check116(a,b,None,pin116)=="held_missing"
bad116=dict(b);bad116["values"]=[2];assert check116(a,bad116,record116,pin116)=="held_digest"
print("ACCESS R116: six held.")

def evidence117(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record117=evidence117("fictional-declaration-revision-receipt-evidence-desk",pin116,pin115);pin117=pin(record117)
def check117(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record117 or digest!=pin117 or pin(record)!=digest:return "held_scope"
    return check116(a,b,record116,pin116)
assert check117(a,b,record117,pin117)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad117=dict(record117);bad117[k]=val;assert check117(a,b,bad117,pin(bad117))=="held_scope"
assert check117(a,b,None,pin117)=="held_missing"
bad117=dict(b);bad117["values"]=[2];assert check117(a,bad117,record117,pin117)=="held_digest"
print("ACCESS R117: six held.")

def decl118(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record118=decl118("fictional-receipt-evidence-declaration-desk",pin117,pin116);pin118=pin(record118)
def check118(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record118 or digest!=pin118 or pin(record)!=digest:return "held_scope"
    return check117(a,b,record117,pin117)
assert check118(a,b,record118,pin118)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad118=dict(record118);bad118[k]=val;assert check118(a,b,bad118,pin(bad118))=="held_scope"
assert check118(a,b,None,pin118)=="held_missing"
bad118=dict(b);bad118["values"]=[2];assert check118(a,bad118,record118,pin118)=="held_digest"
print("ACCESS R118: six held.")

def revision119(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record119=revision119("fictional-evidence-declaration-revision-desk",pin118,13);pin119=pin(record119)
def check119(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record119 or digest!=pin119 or pin(record)!=digest:return "held_scope"
    return check118(a,b,record118,pin118)
assert check119(a,b,record119,pin119)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",12),("revision",True),("source","wrong")):
    bad119=dict(record119);bad119[k]=val;assert check119(a,b,bad119,pin(bad119))=="held_scope"
assert check119(a,b,None,pin119)=="held_missing"
bad119=dict(b);bad119["values"]=[2];assert check119(a,bad119,record119,pin119)=="held_digest"
print("ACCESS R119: seven held.")

def receipt120(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record120=receipt120("fictional-evidence-declaration-revision-receipt-desk",pin119,pin118);pin120=pin(record120)
def check120(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record120 or digest!=pin120 or pin(record)!=digest:return "held_scope"
    return check119(a,b,record119,pin119)
assert check120(a,b,record120,pin120)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad120=dict(record120);bad120[k]=val;assert check120(a,b,bad120,pin(bad120))=="held_scope"
assert check120(a,b,None,pin120)=="held_missing"
bad120=dict(b);bad120["values"]=[2];assert check120(a,bad120,record120,pin120)=="held_digest"
print("ACCESS R120: six held.")

def evidence121(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record121=evidence121("fictional-declaration-revision-receipt-evidence-desk",pin120,pin119);pin121=pin(record121)
def check121(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record121 or digest!=pin121 or pin(record)!=digest:return "held_scope"
    return check120(a,b,record120,pin120)
assert check121(a,b,record121,pin121)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad121=dict(record121);bad121[k]=val;assert check121(a,b,bad121,pin(bad121))=="held_scope"
assert check121(a,b,None,pin121)=="held_missing"
bad121=dict(b);bad121["values"]=[2];assert check121(a,bad121,record121,pin121)=="held_digest"
print("ACCESS R121: six held.")

def decl122(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record122=decl122("fictional-receipt-evidence-declaration-desk",pin121,pin120);pin122=pin(record122)
def check122(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record122 or digest!=pin122 or pin(record)!=digest:return "held_scope"
    return check121(a,b,record121,pin121)
assert check122(a,b,record122,pin122)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad122=dict(record122);bad122[k]=val;assert check122(a,b,bad122,pin(bad122))=="held_scope"
assert check122(a,b,None,pin122)=="held_missing"
bad122=dict(b);bad122["values"]=[2];assert check122(a,bad122,record122,pin122)=="held_digest"
print("ACCESS R122: six held.")

def revision123(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record123=revision123("fictional-evidence-declaration-revision-desk",pin122,14);pin123=pin(record123)
def check123(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record123 or digest!=pin123 or pin(record)!=digest:return "held_scope"
    return check122(a,b,record122,pin122)
assert check123(a,b,record123,pin123)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",13),("revision",True),("source","wrong")):
    bad123=dict(record123);bad123[k]=val;assert check123(a,b,bad123,pin(bad123))=="held_scope"
assert check123(a,b,None,pin123)=="held_missing"
bad123=dict(b);bad123["values"]=[2];assert check123(a,bad123,record123,pin123)=="held_digest"
print("ACCESS R123: seven held.")

def receipt124(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record124=receipt124("fictional-evidence-declaration-revision-receipt-desk",pin123,pin122);pin124=pin(record124)
def check124(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record124 or digest!=pin124 or pin(record)!=digest:return "held_scope"
    return check123(a,b,record123,pin123)
assert check124(a,b,record124,pin124)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad124=dict(record124);bad124[k]=val;assert check124(a,b,bad124,pin(bad124))=="held_scope"
assert check124(a,b,None,pin124)=="held_missing"
bad124=dict(b);bad124["values"]=[2];assert check124(a,bad124,record124,pin124)=="held_digest"
print("ACCESS R124: six held.")

def evidence125(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record125=evidence125("fictional-declaration-revision-receipt-evidence-desk",pin124,pin123);pin125=pin(record125)
def check125(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record125 or digest!=pin125 or pin(record)!=digest:return "held_scope"
    return check124(a,b,record124,pin124)
assert check125(a,b,record125,pin125)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad125=dict(record125);bad125[k]=val;assert check125(a,b,bad125,pin(bad125))=="held_scope"
assert check125(a,b,None,pin125)=="held_missing"
bad125=dict(b);bad125["values"]=[2];assert check125(a,bad125,record125,pin125)=="held_digest"
print("ACCESS R125: six held.")

def decl126(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record126=decl126("fictional-receipt-evidence-declaration-desk",pin125,pin124);pin126=pin(record126)
def check126(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record126 or digest!=pin126 or pin(record)!=digest:return "held_scope"
    return check125(a,b,record125,pin125)
assert check126(a,b,record126,pin126)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad126=dict(record126);bad126[k]=val;assert check126(a,b,bad126,pin(bad126))=="held_scope"
assert check126(a,b,None,pin126)=="held_missing"
bad126=dict(b);bad126["values"]=[2];assert check126(a,bad126,record126,pin126)=="held_digest"
print("ACCESS R126: six held.")

def revision127(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record127=revision127("fictional-evidence-declaration-revision-desk",pin126,14);pin127=pin(record127)
def check127(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record127 or digest!=pin127 or pin(record)!=digest:return "held_scope"
    return check126(a,b,record126,pin126)
assert check127(a,b,record127,pin127)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",13),("revision",True),("source","wrong")):
    bad127=dict(record127);bad127[k]=val;assert check127(a,b,bad127,pin(bad127))=="held_scope"
assert check127(a,b,None,pin127)=="held_missing"
bad127=dict(b);bad127["values"]=[2];assert check127(a,bad127,record127,pin127)=="held_digest"
print("ACCESS R127: seven held.")

def receipt128(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record128=receipt128("fictional-evidence-declaration-revision-receipt-desk",pin127,pin126);pin128=pin(record128)
def check128(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record128 or digest!=pin128 or pin(record)!=digest:return "held_scope"
    return check127(a,b,record127,pin127)
assert check128(a,b,record128,pin128)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad128=dict(record128);bad128[k]=val;assert check128(a,b,bad128,pin(bad128))=="held_scope"
assert check128(a,b,None,pin128)=="held_missing"
bad128=dict(b);bad128["values"]=[2];assert check128(a,bad128,record128,pin128)=="held_digest"
print("ACCESS R128: six held.")

def evidence129(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record129=evidence129("fictional-declaration-revision-receipt-evidence-desk",pin128,pin127);pin129=pin(record129)
def check129(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record129 or digest!=pin129 or pin(record)!=digest:return "held_scope"
    return check128(a,b,record128,pin128)
assert check129(a,b,record129,pin129)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad129=dict(record129);bad129[k]=val;assert check129(a,b,bad129,pin(bad129))=="held_scope"
assert check129(a,b,None,pin129)=="held_missing"
bad129=dict(b);bad129["values"]=[2];assert check129(a,bad129,record129,pin129)=="held_digest"
print("ACCESS R129: six held.")

def decl130(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record130=decl130("fictional-receipt-evidence-declaration-desk",pin129,pin128);pin130=pin(record130)
def check130(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record130 or digest!=pin130 or pin(record)!=digest:return "held_scope"
    return check129(a,b,record129,pin129)
assert check130(a,b,record130,pin130)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad130=dict(record130);bad130[k]=val;assert check130(a,b,bad130,pin(bad130))=="held_scope"
assert check130(a,b,None,pin130)=="held_missing"
bad130=dict(b);bad130["values"]=[2];assert check130(a,bad130,record130,pin130)=="held_digest"
print("ACCESS R130: six held.")

def revision131(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record131=revision131("fictional-evidence-declaration-revision-desk",pin130,14);pin131=pin(record131)
def check131(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record131 or digest!=pin131 or pin(record)!=digest:return "held_scope"
    return check130(a,b,record130,pin130)
assert check131(a,b,record131,pin131)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",13),("revision",True),("source","wrong")):
    bad131=dict(record131);bad131[k]=val;assert check131(a,b,bad131,pin(bad131))=="held_scope"
assert check131(a,b,None,pin131)=="held_missing"
bad131=dict(b);bad131["values"]=[2];assert check131(a,bad131,record131,pin131)=="held_digest"
print("ACCESS R131: seven held.")

def receipt132(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record132=receipt132("fictional-evidence-declaration-revision-receipt-desk",pin131,pin130);pin132=pin(record132)
def check132(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record132 or digest!=pin132 or pin(record)!=digest:return "held_scope"
    return check131(a,b,record131,pin131)
assert check132(a,b,record132,pin132)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad132=dict(record132);bad132[k]=val;assert check132(a,b,bad132,pin(bad132))=="held_scope"
assert check132(a,b,None,pin132)=="held_missing"
bad132=dict(b);bad132["values"]=[2];assert check132(a,bad132,record132,pin132)=="held_digest"
print("ACCESS R132: six held.")

def evidence133(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record133=evidence133("fictional-declaration-revision-receipt-evidence-desk",pin132,pin131);pin133=pin(record133)
def check133(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record133 or digest!=pin133 or pin(record)!=digest:return "held_scope"
    return check132(a,b,record132,pin132)
assert check133(a,b,record133,pin133)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad133=dict(record133);bad133[k]=val;assert check133(a,b,bad133,pin(bad133))=="held_scope"
assert check133(a,b,None,pin133)=="held_missing"
bad133=dict(b);bad133["values"]=[2];assert check133(a,bad133,record133,pin133)=="held_digest"
print("ACCESS R133: six held.")

def decl134(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record134=decl134("fictional-receipt-evidence-declaration-desk",pin133,pin132);pin134=pin(record134)
def check134(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record134 or digest!=pin134 or pin(record)!=digest:return "held_scope"
    return check133(a,b,record133,pin133)
assert check134(a,b,record134,pin134)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad134=dict(record134);bad134[k]=val;assert check134(a,b,bad134,pin(bad134))=="held_scope"
assert check134(a,b,None,pin134)=="held_missing"
bad134=dict(b);bad134["values"]=[2];assert check134(a,bad134,record134,pin134)=="held_digest"
print("ACCESS R134: six held.")

def revision135(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record135=revision135("fictional-evidence-declaration-revision-desk",pin134,14);pin135=pin(record135)
def check135(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record135 or digest!=pin135 or pin(record)!=digest:return "held_scope"
    return check134(a,b,record134,pin134)
assert check135(a,b,record135,pin135)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",13),("revision",True),("source","wrong")):
    bad135=dict(record135);bad135[k]=val;assert check135(a,b,bad135,pin(bad135))=="held_scope"
assert check135(a,b,None,pin135)=="held_missing"
bad135=dict(b);bad135["values"]=[2];assert check135(a,bad135,record135,pin135)=="held_digest"
print("ACCESS R135: seven held.")

def receipt136(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record136=receipt136("fictional-evidence-declaration-revision-receipt-desk",pin135,pin134);pin136=pin(record136)
def check136(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record136 or digest!=pin136 or pin(record)!=digest:return "held_scope"
    return check135(a,b,record135,pin135)
assert check136(a,b,record136,pin136)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad136=dict(record136);bad136[k]=val;assert check136(a,b,bad136,pin(bad136))=="held_scope"
assert check136(a,b,None,pin136)=="held_missing"
bad136=dict(b);bad136["values"]=[2];assert check136(a,bad136,record136,pin136)=="held_digest"
print("ACCESS R136: six held.")

def evidence137(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record137=evidence137("fictional-declaration-revision-receipt-evidence-desk",pin136,pin135);pin137=pin(record137)
def check137(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record137 or digest!=pin137 or pin(record)!=digest:return "held_scope"
    return check136(a,b,record136,pin136)
assert check137(a,b,record137,pin137)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad137=dict(record137);bad137[k]=val;assert check137(a,b,bad137,pin(bad137))=="held_scope"
assert check137(a,b,None,pin137)=="held_missing"
bad137=dict(b);bad137["values"]=[2];assert check137(a,bad137,record137,pin137)=="held_digest"
print("ACCESS R137: six held.")

def decl138(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record138=decl138("fictional-receipt-evidence-declaration-desk",pin137,pin136);pin138=pin(record138)
def check138(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record138 or digest!=pin138 or pin(record)!=digest:return "held_scope"
    return check137(a,b,record137,pin137)
assert check138(a,b,record138,pin138)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad138=dict(record138);bad138[k]=val;assert check138(a,b,bad138,pin(bad138))=="held_scope"
assert check138(a,b,None,pin138)=="held_missing"
bad138=dict(b);bad138["values"]=[2];assert check138(a,bad138,record138,pin138)=="held_digest"
print("ACCESS R138: six held.")

def revision139(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record139=revision139("fictional-evidence-declaration-revision-desk",pin138,14);pin139=pin(record139)
def check139(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record139 or digest!=pin139 or pin(record)!=digest:return "held_scope"
    return check138(a,b,record138,pin138)
assert check139(a,b,record139,pin139)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",13),("revision",True),("source","wrong")):
    bad139=dict(record139);bad139[k]=val;assert check139(a,b,bad139,pin(bad139))=="held_scope"
assert check139(a,b,None,pin139)=="held_missing"
bad139=dict(b);bad139["values"]=[2];assert check139(a,bad139,record139,pin139)=="held_digest"
print("ACCESS R139: seven held.")

def receipt140(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record140=receipt140("fictional-evidence-declaration-revision-receipt-desk",pin139,pin138);pin140=pin(record140)
def check140(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record140 or digest!=pin140 or pin(record)!=digest:return "held_scope"
    return check139(a,b,record139,pin139)
assert check140(a,b,record140,pin140)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad140=dict(record140);bad140[k]=val;assert check140(a,b,bad140,pin(bad140))=="held_scope"
assert check140(a,b,None,pin140)=="held_missing"
bad140=dict(b);bad140["values"]=[2];assert check140(a,bad140,record140,pin140)=="held_digest"
print("ACCESS R140: six held.")

def evidence141(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record141=evidence141("fictional-declaration-revision-receipt-evidence-desk",pin140,pin139);pin141=pin(record141)
def check141(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record141 or digest!=pin141 or pin(record)!=digest:return "held_scope"
    return check140(a,b,record140,pin140)
assert check141(a,b,record141,pin141)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad141=dict(record141);bad141[k]=val;assert check141(a,b,bad141,pin(bad141))=="held_scope"
assert check141(a,b,None,pin141)=="held_missing"
bad141=dict(b);bad141["values"]=[2];assert check141(a,bad141,record141,pin141)=="held_digest"
print("ACCESS R141: six held.")

def decl142(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record142=decl142("fictional-receipt-evidence-declaration-desk",pin141,pin140);pin142=pin(record142)
def check142(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record142 or digest!=pin142 or pin(record)!=digest:return "held_scope"
    return check141(a,b,record141,pin141)
assert check142(a,b,record142,pin142)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad142=dict(record142);bad142[k]=val;assert check142(a,b,bad142,pin(bad142))=="held_scope"
assert check142(a,b,None,pin142)=="held_missing"
bad142=dict(b);bad142["values"]=[2];assert check142(a,bad142,record142,pin142)=="held_digest"
print("ACCESS R142: six held.")

def revision143(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record143=revision143("fictional-evidence-declaration-revision-desk",pin142,14);pin143=pin(record143)
def check143(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record143 or digest!=pin143 or pin(record)!=digest:return "held_scope"
    return check142(a,b,record142,pin142)
assert check143(a,b,record143,pin143)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",13),("revision",True),("source","wrong")):
    bad143=dict(record143);bad143[k]=val;assert check143(a,b,bad143,pin(bad143))=="held_scope"
assert check143(a,b,None,pin143)=="held_missing"
bad143=dict(b);bad143["values"]=[2];assert check143(a,bad143,record143,pin143)=="held_digest"
print("ACCESS R143: seven held.")

def receipt144(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record144=receipt144("fictional-evidence-declaration-revision-receipt-desk",pin143,pin142);pin144=pin(record144)
def check144(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record144 or digest!=pin144 or pin(record)!=digest:return "held_scope"
    return check143(a,b,record143,pin143)
assert check144(a,b,record144,pin144)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad144=dict(record144);bad144[k]=val;assert check144(a,b,bad144,pin(bad144))=="held_scope"
assert check144(a,b,None,pin144)=="held_missing"
bad144=dict(b);bad144["values"]=[2];assert check144(a,bad144,record144,pin144)=="held_digest"
print("ACCESS R144: six held.")

def evidence145(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record145=evidence145("fictional-declaration-revision-receipt-evidence-desk",pin144,pin143);pin145=pin(record145)
def check145(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record145 or digest!=pin145 or pin(record)!=digest:return "held_scope"
    return check144(a,b,record144,pin144)
assert check145(a,b,record145,pin145)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad145=dict(record145);bad145[k]=val;assert check145(a,b,bad145,pin(bad145))=="held_scope"
assert check145(a,b,None,pin145)=="held_missing"
bad145=dict(b);bad145["values"]=[2];assert check145(a,bad145,record145,pin145)=="held_digest"
print("ACCESS R145: six held.")

def decl146(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record146=decl146("fictional-receipt-evidence-declaration-desk",pin145,pin144);pin146=pin(record146)
def check146(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record146 or digest!=pin146 or pin(record)!=digest:return "held_scope"
    return check145(a,b,record145,pin145)
assert check146(a,b,record146,pin146)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad146=dict(record146);bad146[k]=val;assert check146(a,b,bad146,pin(bad146))=="held_scope"
assert check146(a,b,None,pin146)=="held_missing"
bad146=dict(b);bad146["values"]=[2];assert check146(a,bad146,record146,pin146)=="held_digest"
print("ACCESS R146: six held.")

def revision147(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record147=revision147("fictional-evidence-declaration-revision-desk",pin146,14);pin147=pin(record147)
def check147(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record147 or digest!=pin147 or pin(record)!=digest:return "held_scope"
    return check146(a,b,record146,pin146)
assert check147(a,b,record147,pin147)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",13),("revision",True),("source","wrong")):
    bad147=dict(record147);bad147[k]=val;assert check147(a,b,bad147,pin(bad147))=="held_scope"
assert check147(a,b,None,pin147)=="held_missing"
bad147=dict(b);bad147["values"]=[2];assert check147(a,bad147,record147,pin147)=="held_digest"
print("ACCESS R147: seven held.")

def receipt148(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record148=receipt148("fictional-evidence-declaration-revision-receipt-desk",pin147,pin146);pin148=pin(record148)
def check148(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record148 or digest!=pin148 or pin(record)!=digest:return "held_scope"
    return check147(a,b,record147,pin147)
assert check148(a,b,record148,pin148)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad148=dict(record148);bad148[k]=val;assert check148(a,b,bad148,pin(bad148))=="held_scope"
assert check148(a,b,None,pin148)=="held_missing"
bad148=dict(b);bad148["values"]=[2];assert check148(a,bad148,record148,pin148)=="held_digest"
print("ACCESS R148: six held.")

def evidence149(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record149=evidence149("fictional-declaration-revision-receipt-evidence-desk",pin148,pin147);pin149=pin(record149)
def check149(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record149 or digest!=pin149 or pin(record)!=digest:return "held_scope"
    return check148(a,b,record148,pin148)
assert check149(a,b,record149,pin149)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad149=dict(record149);bad149[k]=val;assert check149(a,b,bad149,pin(bad149))=="held_scope"
assert check149(a,b,None,pin149)=="held_missing"
bad149=dict(b);bad149["values"]=[2];assert check149(a,bad149,record149,pin149)=="held_digest"
print("ACCESS R149: six held.")

def decl150(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record150=decl150("fictional-receipt-evidence-declaration-desk",pin149,pin148);pin150=pin(record150)
def check150(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record150 or digest!=pin150 or pin(record)!=digest:return "held_scope"
    return check149(a,b,record149,pin149)
assert check150(a,b,record150,pin150)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad150=dict(record150);bad150[k]=val;assert check150(a,b,bad150,pin(bad150))=="held_scope"
assert check150(a,b,None,pin150)=="held_missing"
bad150=dict(b);bad150["values"]=[2];assert check150(a,bad150,record150,pin150)=="held_digest"
print("ACCESS R150: six held.")

def revision151(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record151=revision151("fictional-evidence-declaration-revision-desk",pin150,15);pin151=pin(record151)
def check151(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record151 or digest!=pin151 or pin(record)!=digest:return "held_scope"
    return check150(a,b,record150,pin150)
assert check151(a,b,record151,pin151)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",14),("revision",True),("source","wrong")):
    bad151=dict(record151);bad151[k]=val;assert check151(a,b,bad151,pin(bad151))=="held_scope"
assert check151(a,b,None,pin151)=="held_missing"
bad151=dict(b);bad151["values"]=[2];assert check151(a,bad151,record151,pin151)=="held_digest"
print("ACCESS R151: seven held.")

def receipt152(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record152=receipt152("fictional-evidence-declaration-revision-receipt-desk",pin151,pin150);pin152=pin(record152)
def check152(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record152 or digest!=pin152 or pin(record)!=digest:return "held_scope"
    return check151(a,b,record151,pin151)
assert check152(a,b,record152,pin152)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad152=dict(record152);bad152[k]=val;assert check152(a,b,bad152,pin(bad152))=="held_scope"
assert check152(a,b,None,pin152)=="held_missing"
bad152=dict(b);bad152["values"]=[2];assert check152(a,bad152,record152,pin152)=="held_digest"
print("ACCESS R152: six held.")

def evidence153(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record153=evidence153("fictional-declaration-revision-receipt-evidence-desk",pin152,pin151);pin153=pin(record153)
def check153(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record153 or digest!=pin153 or pin(record)!=digest:return "held_scope"
    return check152(a,b,record152,pin152)
assert check153(a,b,record153,pin153)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad153=dict(record153);bad153[k]=val;assert check153(a,b,bad153,pin(bad153))=="held_scope"
assert check153(a,b,None,pin153)=="held_missing"
bad153=dict(b);bad153["values"]=[2];assert check153(a,bad153,record153,pin153)=="held_digest"
print("ACCESS R153: six held.")

def decl154(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record154=decl154("fictional-receipt-evidence-declaration-desk",pin153,pin152);pin154=pin(record154)
def check154(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record154 or digest!=pin154 or pin(record)!=digest:return "held_scope"
    return check153(a,b,record153,pin153)
assert check154(a,b,record154,pin154)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad154=dict(record154);bad154[k]=val;assert check154(a,b,bad154,pin(bad154))=="held_scope"
assert check154(a,b,None,pin154)=="held_missing"
bad154=dict(b);bad154["values"]=[2];assert check154(a,bad154,record154,pin154)=="held_digest"
print("ACCESS R154: six held.")

def revision155(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record155=revision155("fictional-evidence-declaration-revision-desk",pin154,16);pin155=pin(record155)
def check155(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record155 or digest!=pin155 or pin(record)!=digest:return "held_scope"
    return check154(a,b,record154,pin154)
assert check155(a,b,record155,pin155)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",15),("revision",True),("source","wrong")):
    bad155=dict(record155);bad155[k]=val;assert check155(a,b,bad155,pin(bad155))=="held_scope"
assert check155(a,b,None,pin155)=="held_missing"
bad155=dict(b);bad155["values"]=[2];assert check155(a,bad155,record155,pin155)=="held_digest"
print("ACCESS R155: seven held.")

def receipt156(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record156=receipt156("fictional-evidence-declaration-revision-receipt-desk",pin155,pin154);pin156=pin(record156)
def check156(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record156 or digest!=pin156 or pin(record)!=digest:return "held_scope"
    return check155(a,b,record155,pin155)
assert check156(a,b,record156,pin156)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad156=dict(record156);bad156[k]=val;assert check156(a,b,bad156,pin(bad156))=="held_scope"
assert check156(a,b,None,pin156)=="held_missing"
bad156=dict(b);bad156["values"]=[2];assert check156(a,bad156,record156,pin156)=="held_digest"
print("ACCESS R156: six held.")

def evidence157(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record157=evidence157("fictional-declaration-revision-receipt-evidence-desk",pin156,pin155);pin157=pin(record157)
def check157(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record157 or digest!=pin157 or pin(record)!=digest:return "held_scope"
    return check156(a,b,record156,pin156)
assert check157(a,b,record157,pin157)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad157=dict(record157);bad157[k]=val;assert check157(a,b,bad157,pin(bad157))=="held_scope"
assert check157(a,b,None,pin157)=="held_missing"
bad157=dict(b);bad157["values"]=[2];assert check157(a,bad157,record157,pin157)=="held_digest"
print("ACCESS R157: six held.")

def decl158(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record158=decl158("fictional-receipt-evidence-declaration-desk",pin157,pin156);pin158=pin(record158)
def check158(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record158 or digest!=pin158 or pin(record)!=digest:return "held_scope"
    return check157(a,b,record157,pin157)
assert check158(a,b,record158,pin158)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad158=dict(record158);bad158[k]=val;assert check158(a,b,bad158,pin(bad158))=="held_scope"
assert check158(a,b,None,pin158)=="held_missing"
bad158=dict(b);bad158["values"]=[2];assert check158(a,bad158,record158,pin158)=="held_digest"
print("ACCESS R158: six held.")

def revision159(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record159=revision159("fictional-evidence-declaration-revision-desk",pin158,17);pin159=pin(record159)
def check159(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record159 or digest!=pin159 or pin(record)!=digest:return "held_scope"
    return check158(a,b,record158,pin158)
assert check159(a,b,record159,pin159)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",16),("revision",True),("source","wrong")):
    bad159=dict(record159);bad159[k]=val;assert check159(a,b,bad159,pin(bad159))=="held_scope"
assert check159(a,b,None,pin159)=="held_missing"
bad159=dict(b);bad159["values"]=[2];assert check159(a,bad159,record159,pin159)=="held_digest"
print("ACCESS R159: seven held.")

def receipt160(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record160=receipt160("fictional-evidence-declaration-revision-receipt-desk",pin159,pin158);pin160=pin(record160)
def check160(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record160 or digest!=pin160 or pin(record)!=digest:return "held_scope"
    return check159(a,b,record159,pin159)
assert check160(a,b,record160,pin160)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad160=dict(record160);bad160[k]=val;assert check160(a,b,bad160,pin(bad160))=="held_scope"
assert check160(a,b,None,pin160)=="held_missing"
bad160=dict(b);bad160["values"]=[2];assert check160(a,bad160,record160,pin160)=="held_digest"
print("ACCESS R160: six held.")

def evidence161(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record161=evidence161("fictional-declaration-revision-receipt-evidence-desk",pin160,pin159);pin161=pin(record161)
def check161(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record161 or digest!=pin161 or pin(record)!=digest:return "held_scope"
    return check160(a,b,record160,pin160)
assert check161(a,b,record161,pin161)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad161=dict(record161);bad161[k]=val;assert check161(a,b,bad161,pin(bad161))=="held_scope"
assert check161(a,b,None,pin161)=="held_missing"
bad161=dict(b);bad161["values"]=[2];assert check161(a,bad161,record161,pin161)=="held_digest"
print("ACCESS R161: six held.")

def decl162(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record162=decl162("fictional-receipt-evidence-declaration-desk",pin161,pin160);pin162=pin(record162)
def check162(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record162 or digest!=pin162 or pin(record)!=digest:return "held_scope"
    return check161(a,b,record161,pin161)
assert check162(a,b,record162,pin162)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad162=dict(record162);bad162[k]=val;assert check162(a,b,bad162,pin(bad162))=="held_scope"
assert check162(a,b,None,pin162)=="held_missing"
bad162=dict(b);bad162["values"]=[2];assert check162(a,bad162,record162,pin162)=="held_digest"
print("ACCESS R162: six held.")

def revision163(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record163=revision163("fictional-evidence-declaration-revision-desk",pin162,18);pin163=pin(record163)
def check163(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record163 or digest!=pin163 or pin(record)!=digest:return "held_scope"
    return check162(a,b,record162,pin162)
assert check163(a,b,record163,pin163)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",17),("revision",True),("source","wrong")):
    bad163=dict(record163);bad163[k]=val;assert check163(a,b,bad163,pin(bad163))=="held_scope"
assert check163(a,b,None,pin163)=="held_missing"
bad163=dict(b);bad163["values"]=[2];assert check163(a,bad163,record163,pin163)=="held_digest"
print("ACCESS R163: seven held.")

def receipt164(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record164=receipt164("fictional-evidence-declaration-revision-receipt-desk",pin163,pin162);pin164=pin(record164)
def check164(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record164 or digest!=pin164 or pin(record)!=digest:return "held_scope"
    return check163(a,b,record163,pin163)
assert check164(a,b,record164,pin164)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad164=dict(record164);bad164[k]=val;assert check164(a,b,bad164,pin(bad164))=="held_scope"
assert check164(a,b,None,pin164)=="held_missing"
bad164=dict(b);bad164["values"]=[2];assert check164(a,bad164,record164,pin164)=="held_digest"
print("ACCESS R164: six held.")

def evidence165(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record165=evidence165("fictional-declaration-revision-receipt-evidence-desk",pin164,pin163);pin165=pin(record165)
def check165(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record165 or digest!=pin165 or pin(record)!=digest:return "held_scope"
    return check164(a,b,record164,pin164)
assert check165(a,b,record165,pin165)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad165=dict(record165);bad165[k]=val;assert check165(a,b,bad165,pin(bad165))=="held_scope"
assert check165(a,b,None,pin165)=="held_missing"
bad165=dict(b);bad165["values"]=[2];assert check165(a,bad165,record165,pin165)=="held_digest"
print("ACCESS R165: six held.")

def decl166(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record166=decl166("fictional-receipt-evidence-declaration-desk",pin165,pin164);pin166=pin(record166)
def check166(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record166 or digest!=pin166 or pin(record)!=digest:return "held_scope"
    return check165(a,b,record165,pin165)
assert check166(a,b,record166,pin166)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad166=dict(record166);bad166[k]=val;assert check166(a,b,bad166,pin(bad166))=="held_scope"
assert check166(a,b,None,pin166)=="held_missing"
bad166=dict(b);bad166["values"]=[2];assert check166(a,bad166,record166,pin166)=="held_digest"
print("ACCESS R166: six held.")

def revision167(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record167=revision167("fictional-evidence-declaration-revision-desk",pin166,19);pin167=pin(record167)
def check167(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record167 or digest!=pin167 or pin(record)!=digest:return "held_scope"
    return check166(a,b,record166,pin166)
assert check167(a,b,record167,pin167)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",18),("revision",True),("source","wrong")):
    bad167=dict(record167);bad167[k]=val;assert check167(a,b,bad167,pin(bad167))=="held_scope"
assert check167(a,b,None,pin167)=="held_missing"
bad167=dict(b);bad167["values"]=[2];assert check167(a,bad167,record167,pin167)=="held_digest"
print("ACCESS R167: seven held.")

def receipt168(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record168=receipt168("fictional-evidence-declaration-revision-receipt-desk",pin167,pin166);pin168=pin(record168)
def check168(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record168 or digest!=pin168 or pin(record)!=digest:return "held_scope"
    return check167(a,b,record167,pin167)
assert check168(a,b,record168,pin168)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad168=dict(record168);bad168[k]=val;assert check168(a,b,bad168,pin(bad168))=="held_scope"
assert check168(a,b,None,pin168)=="held_missing"
bad168=dict(b);bad168["values"]=[2];assert check168(a,bad168,record168,pin168)=="held_digest"
print("ACCESS R168: six held.")

def evidence169(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record169=evidence169("fictional-declaration-revision-receipt-evidence-desk",pin168,pin167);pin169=pin(record169)
def check169(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record169 or digest!=pin169 or pin(record)!=digest:return "held_scope"
    return check168(a,b,record168,pin168)
assert check169(a,b,record169,pin169)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad169=dict(record169);bad169[k]=val;assert check169(a,b,bad169,pin(bad169))=="held_scope"
assert check169(a,b,None,pin169)=="held_missing"
bad169=dict(b);bad169["values"]=[2];assert check169(a,bad169,record169,pin169)=="held_digest"
print("ACCESS R169: six held.")

def decl170(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record170=decl170("fictional-receipt-evidence-declaration-desk",pin169,pin168);pin170=pin(record170)
def check170(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record170 or digest!=pin170 or pin(record)!=digest:return "held_scope"
    return check169(a,b,record169,pin169)
assert check170(a,b,record170,pin170)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad170=dict(record170);bad170[k]=val;assert check170(a,b,bad170,pin(bad170))=="held_scope"
assert check170(a,b,None,pin170)=="held_missing"
bad170=dict(b);bad170["values"]=[2];assert check170(a,bad170,record170,pin170)=="held_digest"
print("ACCESS R170: six held.")

def revision171(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record171=revision171("fictional-evidence-declaration-revision-desk",pin170,20);pin171=pin(record171)
def check171(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record171 or digest!=pin171 or pin(record)!=digest:return "held_scope"
    return check170(a,b,record170,pin170)
assert check171(a,b,record171,pin171)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",19),("revision",True),("source","wrong")):
    bad171=dict(record171);bad171[k]=val;assert check171(a,b,bad171,pin(bad171))=="held_scope"
assert check171(a,b,None,pin171)=="held_missing"
bad171=dict(b);bad171["values"]=[2];assert check171(a,bad171,record171,pin171)=="held_digest"
print("ACCESS R171: seven held.")

def receipt172(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record172=receipt172("fictional-evidence-declaration-revision-receipt-desk",pin171,pin170);pin172=pin(record172)
def check172(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record172 or digest!=pin172 or pin(record)!=digest:return "held_scope"
    return check171(a,b,record171,pin171)
assert check172(a,b,record172,pin172)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad172=dict(record172);bad172[k]=val;assert check172(a,b,bad172,pin(bad172))=="held_scope"
assert check172(a,b,None,pin172)=="held_missing"
bad172=dict(b);bad172["values"]=[2];assert check172(a,bad172,record172,pin172)=="held_digest"
print("ACCESS R172: six held.")

def evidence173(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record173=evidence173("fictional-declaration-revision-receipt-evidence-desk",pin172,pin171);pin173=pin(record173)
def check173(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record173 or digest!=pin173 or pin(record)!=digest:return "held_scope"
    return check172(a,b,record172,pin172)
assert check173(a,b,record173,pin173)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad173=dict(record173);bad173[k]=val;assert check173(a,b,bad173,pin(bad173))=="held_scope"
assert check173(a,b,None,pin173)=="held_missing"
bad173=dict(b);bad173["values"]=[2];assert check173(a,bad173,record173,pin173)=="held_digest"
print("ACCESS R173: six held.")

def decl174(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record174=decl174("fictional-receipt-evidence-declaration-desk",pin173,pin172);pin174=pin(record174)
def check174(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record174 or digest!=pin174 or pin(record)!=digest:return "held_scope"
    return check173(a,b,record173,pin173)
assert check174(a,b,record174,pin174)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad174=dict(record174);bad174[k]=val;assert check174(a,b,bad174,pin(bad174))=="held_scope"
assert check174(a,b,None,pin174)=="held_missing"
bad174=dict(b);bad174["values"]=[2];assert check174(a,bad174,record174,pin174)=="held_digest"
print("ACCESS R174: six held.")

def revision175(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record175=revision175("fictional-evidence-declaration-revision-desk",pin174,21);pin175=pin(record175)
def check175(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record175 or digest!=pin175 or pin(record)!=digest:return "held_scope"
    return check174(a,b,record174,pin174)
assert check175(a,b,record175,pin175)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",20),("revision",True),("source","wrong")):
    bad175=dict(record175);bad175[k]=val;assert check175(a,b,bad175,pin(bad175))=="held_scope"
assert check175(a,b,None,pin175)=="held_missing"
bad175=dict(b);bad175["values"]=[2];assert check175(a,bad175,record175,pin175)=="held_digest"
print("ACCESS R175: seven held.")

def receipt176(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record176=receipt176("fictional-evidence-declaration-revision-receipt-desk",pin175,pin174);pin176=pin(record176)
def check176(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record176 or digest!=pin176 or pin(record)!=digest:return "held_scope"
    return check175(a,b,record175,pin175)
assert check176(a,b,record176,pin176)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad176=dict(record176);bad176[k]=val;assert check176(a,b,bad176,pin(bad176))=="held_scope"
assert check176(a,b,None,pin176)=="held_missing"
bad176=dict(b);bad176["values"]=[2];assert check176(a,bad176,record176,pin176)=="held_digest"
print("ACCESS R176: six held.")

def evidence177(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record177=evidence177("fictional-declaration-revision-receipt-evidence-desk",pin176,pin175);pin177=pin(record177)
def check177(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record177 or digest!=pin177 or pin(record)!=digest:return "held_scope"
    return check176(a,b,record176,pin176)
assert check177(a,b,record177,pin177)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad177=dict(record177);bad177[k]=val;assert check177(a,b,bad177,pin(bad177))=="held_scope"
assert check177(a,b,None,pin177)=="held_missing"
bad177=dict(b);bad177["values"]=[2];assert check177(a,bad177,record177,pin177)=="held_digest"
print("ACCESS R177: six held.")

def decl178(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record178=decl178("fictional-receipt-evidence-declaration-desk",pin177,pin176);pin178=pin(record178)
def check178(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record178 or digest!=pin178 or pin(record)!=digest:return "held_scope"
    return check177(a,b,record177,pin177)
assert check178(a,b,record178,pin178)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad178=dict(record178);bad178[k]=val;assert check178(a,b,bad178,pin(bad178))=="held_scope"
assert check178(a,b,None,pin178)=="held_missing"
bad178=dict(b);bad178["values"]=[2];assert check178(a,bad178,record178,pin178)=="held_digest"
print("ACCESS R178: six held.")

def revision179(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record179=revision179("fictional-evidence-declaration-revision-desk",pin178,22);pin179=pin(record179)
def check179(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record179 or digest!=pin179 or pin(record)!=digest:return "held_scope"
    return check178(a,b,record178,pin178)
assert check179(a,b,record179,pin179)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",21),("revision",True),("source","wrong")):
    bad179=dict(record179);bad179[k]=val;assert check179(a,b,bad179,pin(bad179))=="held_scope"
assert check179(a,b,None,pin179)=="held_missing"
bad179=dict(b);bad179["values"]=[2];assert check179(a,bad179,record179,pin179)=="held_digest"
print("ACCESS R179: seven held.")

def receipt180(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record180=receipt180("fictional-evidence-declaration-revision-receipt-desk",pin179,pin178);pin180=pin(record180)
def check180(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record180 or digest!=pin180 or pin(record)!=digest:return "held_scope"
    return check179(a,b,record179,pin179)
assert check180(a,b,record180,pin180)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad180=dict(record180);bad180[k]=val;assert check180(a,b,bad180,pin(bad180))=="held_scope"
assert check180(a,b,None,pin180)=="held_missing"
bad180=dict(b);bad180["values"]=[2];assert check180(a,bad180,record180,pin180)=="held_digest"
print("ACCESS R180: six held.")

def evidence181(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record181=evidence181("fictional-declaration-revision-receipt-evidence-desk",pin180,pin179);pin181=pin(record181)
def check181(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record181 or digest!=pin181 or pin(record)!=digest:return "held_scope"
    return check180(a,b,record180,pin180)
assert check181(a,b,record181,pin181)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad181=dict(record181);bad181[k]=val;assert check181(a,b,bad181,pin(bad181))=="held_scope"
assert check181(a,b,None,pin181)=="held_missing"
bad181=dict(b);bad181["values"]=[2];assert check181(a,bad181,record181,pin181)=="held_digest"
print("ACCESS R181: six held.")

def decl182(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record182=decl182("fictional-receipt-evidence-declaration-desk",pin181,pin180);pin182=pin(record182)
def check182(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record182 or digest!=pin182 or pin(record)!=digest:return "held_scope"
    return check181(a,b,record181,pin181)
assert check182(a,b,record182,pin182)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad182=dict(record182);bad182[k]=val;assert check182(a,b,bad182,pin(bad182))=="held_scope"
assert check182(a,b,None,pin182)=="held_missing"
bad182=dict(b);bad182["values"]=[2];assert check182(a,bad182,record182,pin182)=="held_digest"
print("ACCESS R182: six held.")

def revision183(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record183=revision183("fictional-evidence-declaration-revision-desk",pin182,23);pin183=pin(record183)
def check183(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record183 or digest!=pin183 or pin(record)!=digest:return "held_scope"
    return check182(a,b,record182,pin182)
assert check183(a,b,record183,pin183)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",22),("revision",True),("source","wrong")):
    bad183=dict(record183);bad183[k]=val;assert check183(a,b,bad183,pin(bad183))=="held_scope"
assert check183(a,b,None,pin183)=="held_missing"
bad183=dict(b);bad183["values"]=[2];assert check183(a,bad183,record183,pin183)=="held_digest"
print("ACCESS R183: seven held.")

def receipt184(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record184=receipt184("fictional-evidence-declaration-revision-receipt-desk",pin183,pin182);pin184=pin(record184)
def check184(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record184 or digest!=pin184 or pin(record)!=digest:return "held_scope"
    return check183(a,b,record183,pin183)
assert check184(a,b,record184,pin184)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad184=dict(record184);bad184[k]=val;assert check184(a,b,bad184,pin(bad184))=="held_scope"
assert check184(a,b,None,pin184)=="held_missing"
bad184=dict(b);bad184["values"]=[2];assert check184(a,bad184,record184,pin184)=="held_digest"
print("ACCESS R184: six held.")

def evidence185(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record185=evidence185("fictional-declaration-revision-receipt-evidence-desk",pin184,pin183);pin185=pin(record185)
def check185(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record185 or digest!=pin185 or pin(record)!=digest:return "held_scope"
    return check184(a,b,record184,pin184)
assert check185(a,b,record185,pin185)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad185=dict(record185);bad185[k]=val;assert check185(a,b,bad185,pin(bad185))=="held_scope"
assert check185(a,b,None,pin185)=="held_missing"
bad185=dict(b);bad185["values"]=[2];assert check185(a,bad185,record185,pin185)=="held_digest"
print("ACCESS R185: six held.")

def decl186(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record186=decl186("fictional-receipt-evidence-declaration-desk",pin185,pin184);pin186=pin(record186)
def check186(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record186 or digest!=pin186 or pin(record)!=digest:return "held_scope"
    return check185(a,b,record185,pin185)
assert check186(a,b,record186,pin186)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad186=dict(record186);bad186[k]=val;assert check186(a,b,bad186,pin(bad186))=="held_scope"
assert check186(a,b,None,pin186)=="held_missing"
bad186=dict(b);bad186["values"]=[2];assert check186(a,bad186,record186,pin186)=="held_digest"
print("ACCESS R186: six held.")

def revision187(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record187=revision187("fictional-evidence-declaration-revision-desk",pin186,24);pin187=pin(record187)
def check187(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record187 or digest!=pin187 or pin(record)!=digest:return "held_scope"
    return check186(a,b,record186,pin186)
assert check187(a,b,record187,pin187)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",23),("revision",True),("source","wrong")):
    bad187=dict(record187);bad187[k]=val;assert check187(a,b,bad187,pin(bad187))=="held_scope"
assert check187(a,b,None,pin187)=="held_missing"
bad187=dict(b);bad187["values"]=[2];assert check187(a,bad187,record187,pin187)=="held_digest"
print("ACCESS R187: seven held.")

def receipt188(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record188=receipt188("fictional-evidence-declaration-revision-receipt-desk",pin187,pin186);pin188=pin(record188)
def check188(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record188 or digest!=pin188 or pin(record)!=digest:return "held_scope"
    return check187(a,b,record187,pin187)
assert check188(a,b,record188,pin188)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad188=dict(record188);bad188[k]=val;assert check188(a,b,bad188,pin(bad188))=="held_scope"
assert check188(a,b,None,pin188)=="held_missing"
bad188=dict(b);bad188["values"]=[2];assert check188(a,bad188,record188,pin188)=="held_digest"
print("ACCESS R188: six held.")

def evidence189(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record189=evidence189("fictional-declaration-revision-receipt-evidence-desk",pin188,pin187);pin189=pin(record189)
def check189(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record189 or digest!=pin189 or pin(record)!=digest:return "held_scope"
    return check188(a,b,record188,pin188)
assert check189(a,b,record189,pin189)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad189=dict(record189);bad189[k]=val;assert check189(a,b,bad189,pin(bad189))=="held_scope"
assert check189(a,b,None,pin189)=="held_missing"
bad189=dict(b);bad189["values"]=[2];assert check189(a,bad189,record189,pin189)=="held_digest"
print("ACCESS R189: six held.")

def decl190(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record190=decl190("fictional-receipt-evidence-declaration-desk",pin189,pin188);pin190=pin(record190)
def check190(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record190 or digest!=pin190 or pin(record)!=digest:return "held_scope"
    return check189(a,b,record189,pin189)
assert check190(a,b,record190,pin190)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad190=dict(record190);bad190[k]=val;assert check190(a,b,bad190,pin(bad190))=="held_scope"
assert check190(a,b,None,pin190)=="held_missing"
bad190=dict(b);bad190["values"]=[2];assert check190(a,bad190,record190,pin190)=="held_digest"
print("ACCESS R190: six held.")

def revision191(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record191=revision191("fictional-evidence-declaration-revision-desk",pin190,25);pin191=pin(record191)
def check191(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record191 or digest!=pin191 or pin(record)!=digest:return "held_scope"
    return check190(a,b,record190,pin190)
assert check191(a,b,record191,pin191)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",24),("revision",True),("source","wrong")):
    bad191=dict(record191);bad191[k]=val;assert check191(a,b,bad191,pin(bad191))=="held_scope"
assert check191(a,b,None,pin191)=="held_missing"
bad191=dict(b);bad191["values"]=[2];assert check191(a,bad191,record191,pin191)=="held_digest"
print("ACCESS R191: seven held.")

def receipt192(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record192=receipt192("fictional-evidence-declaration-revision-receipt-desk",pin191,pin190);pin192=pin(record192)
def check192(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record192 or digest!=pin192 or pin(record)!=digest:return "held_scope"
    return check191(a,b,record191,pin191)
assert check192(a,b,record192,pin192)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad192=dict(record192);bad192[k]=val;assert check192(a,b,bad192,pin(bad192))=="held_scope"
assert check192(a,b,None,pin192)=="held_missing"
bad192=dict(b);bad192["values"]=[2];assert check192(a,bad192,record192,pin192)=="held_digest"
print("ACCESS R192: six held.")

def evidence193(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record193=evidence193("fictional-declaration-revision-receipt-evidence-desk",pin192,pin191);pin193=pin(record193)
def check193(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record193 or digest!=pin193 or pin(record)!=digest:return "held_scope"
    return check192(a,b,record192,pin192)
assert check193(a,b,record193,pin193)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad193=dict(record193);bad193[k]=val;assert check193(a,b,bad193,pin(bad193))=="held_scope"
assert check193(a,b,None,pin193)=="held_missing"
bad193=dict(b);bad193["values"]=[2];assert check193(a,bad193,record193,pin193)=="held_digest"
print("ACCESS R193: six held.")

def decl194(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record194=decl194("fictional-receipt-evidence-declaration-desk",pin193,pin192);pin194=pin(record194)
def check194(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record194 or digest!=pin194 or pin(record)!=digest:return "held_scope"
    return check193(a,b,record193,pin193)
assert check194(a,b,record194,pin194)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad194=dict(record194);bad194[k]=val;assert check194(a,b,bad194,pin(bad194))=="held_scope"
assert check194(a,b,None,pin194)=="held_missing"
bad194=dict(b);bad194["values"]=[2];assert check194(a,bad194,record194,pin194)=="held_digest"
print("ACCESS R194: six held.")

def revision195(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record195=revision195("fictional-evidence-declaration-revision-desk",pin194,26);pin195=pin(record195)
def check195(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record195 or digest!=pin195 or pin(record)!=digest:return "held_scope"
    return check194(a,b,record194,pin194)
assert check195(a,b,record195,pin195)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",25),("revision",True),("source","wrong")):
    bad195=dict(record195);bad195[k]=val;assert check195(a,b,bad195,pin(bad195))=="held_scope"
assert check195(a,b,None,pin195)=="held_missing"
bad195=dict(b);bad195["values"]=[2];assert check195(a,bad195,record195,pin195)=="held_digest"
print("ACCESS R195: seven held.")

def receipt196(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record196=receipt196("fictional-evidence-declaration-revision-receipt-desk",pin195,pin194);pin196=pin(record196)
def check196(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record196 or digest!=pin196 or pin(record)!=digest:return "held_scope"
    return check195(a,b,record195,pin195)
assert check196(a,b,record196,pin196)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad196=dict(record196);bad196[k]=val;assert check196(a,b,bad196,pin(bad196))=="held_scope"
assert check196(a,b,None,pin196)=="held_missing"
bad196=dict(b);bad196["values"]=[2];assert check196(a,bad196,record196,pin196)=="held_digest"
print("ACCESS R196: six held.")

def evidence197(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record197=evidence197("fictional-declaration-revision-receipt-evidence-desk",pin196,pin195);pin197=pin(record197)
def check197(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record197 or digest!=pin197 or pin(record)!=digest:return "held_scope"
    return check196(a,b,record196,pin196)
assert check197(a,b,record197,pin197)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad197=dict(record197);bad197[k]=val;assert check197(a,b,bad197,pin(bad197))=="held_scope"
assert check197(a,b,None,pin197)=="held_missing"
bad197=dict(b);bad197["values"]=[2];assert check197(a,bad197,record197,pin197)=="held_digest"
print("ACCESS R197: six held.")

def decl198(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record198=decl198("fictional-receipt-evidence-declaration-desk",pin197,pin196);pin198=pin(record198)
def check198(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record198 or digest!=pin198 or pin(record)!=digest:return "held_scope"
    return check197(a,b,record197,pin197)
assert check198(a,b,record198,pin198)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad198=dict(record198);bad198[k]=val;assert check198(a,b,bad198,pin(bad198))=="held_scope"
assert check198(a,b,None,pin198)=="held_missing"
bad198=dict(b);bad198["values"]=[2];assert check198(a,bad198,record198,pin198)=="held_digest"
print("ACCESS R198: six held.")

def revision199(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record199=revision199("fictional-evidence-declaration-revision-desk",pin198,27);pin199=pin(record199)
def check199(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record199 or digest!=pin199 or pin(record)!=digest:return "held_scope"
    return check198(a,b,record198,pin198)
assert check199(a,b,record199,pin199)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",26),("revision",True),("source","wrong")):
    bad199=dict(record199);bad199[k]=val;assert check199(a,b,bad199,pin(bad199))=="held_scope"
assert check199(a,b,None,pin199)=="held_missing"
bad199=dict(b);bad199["values"]=[2];assert check199(a,bad199,record199,pin199)=="held_digest"
print("ACCESS R199: seven held.")

def receipt200(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record200=receipt200("fictional-evidence-declaration-revision-receipt-desk",pin199,pin198);pin200=pin(record200)
def check200(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record200 or digest!=pin200 or pin(record)!=digest:return "held_scope"
    return check199(a,b,record199,pin199)
assert check200(a,b,record200,pin200)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad200=dict(record200);bad200[k]=val;assert check200(a,b,bad200,pin(bad200))=="held_scope"
assert check200(a,b,None,pin200)=="held_missing"
bad200=dict(b);bad200["values"]=[2];assert check200(a,bad200,record200,pin200)=="held_digest"
print("ACCESS R200: six held.")

def evidence201(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record201=evidence201("fictional-declaration-revision-receipt-evidence-desk",pin200,pin199);pin201=pin(record201)
def check201(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record201 or digest!=pin201 or pin(record)!=digest:return "held_scope"
    return check200(a,b,record200,pin200)
assert check201(a,b,record201,pin201)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad201=dict(record201);bad201[k]=val;assert check201(a,b,bad201,pin(bad201))=="held_scope"
assert check201(a,b,None,pin201)=="held_missing"
bad201=dict(b);bad201["values"]=[2];assert check201(a,bad201,record201,pin201)=="held_digest"
print("ACCESS R201: six held.")

def decl202(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record202=decl202("fictional-receipt-evidence-declaration-desk",pin201,pin200);pin202=pin(record202)
def check202(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record202 or digest!=pin202 or pin(record)!=digest:return "held_scope"
    return check201(a,b,record201,pin201)
assert check202(a,b,record202,pin202)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad202=dict(record202);bad202[k]=val;assert check202(a,b,bad202,pin(bad202))=="held_scope"
assert check202(a,b,None,pin202)=="held_missing"
bad202=dict(b);bad202["values"]=[2];assert check202(a,bad202,record202,pin202)=="held_digest"
print("ACCESS R202: six held.")

def revision203(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record203=revision203("fictional-evidence-declaration-revision-desk",pin202,28);pin203=pin(record203)
def check203(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record203 or digest!=pin203 or pin(record)!=digest:return "held_scope"
    return check202(a,b,record202,pin202)
assert check203(a,b,record203,pin203)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",27),("revision",True),("source","wrong")):
    bad203=dict(record203);bad203[k]=val;assert check203(a,b,bad203,pin(bad203))=="held_scope"
assert check203(a,b,None,pin203)=="held_missing"
bad203=dict(b);bad203["values"]=[2];assert check203(a,bad203,record203,pin203)=="held_digest"
print("ACCESS R203: seven held.")

def receipt204(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record204=receipt204("fictional-evidence-declaration-revision-receipt-desk",pin203,pin202);pin204=pin(record204)
def check204(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record204 or digest!=pin204 or pin(record)!=digest:return "held_scope"
    return check203(a,b,record203,pin203)
assert check204(a,b,record204,pin204)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad204=dict(record204);bad204[k]=val;assert check204(a,b,bad204,pin(bad204))=="held_scope"
assert check204(a,b,None,pin204)=="held_missing"
bad204=dict(b);bad204["values"]=[2];assert check204(a,bad204,record204,pin204)=="held_digest"
print("ACCESS R204: six held.")

def evidence205(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record205=evidence205("fictional-declaration-revision-receipt-evidence-desk",pin204,pin203);pin205=pin(record205)
def check205(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record205 or digest!=pin205 or pin(record)!=digest:return "held_scope"
    return check204(a,b,record204,pin204)
assert check205(a,b,record205,pin205)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad205=dict(record205);bad205[k]=val;assert check205(a,b,bad205,pin(bad205))=="held_scope"
assert check205(a,b,None,pin205)=="held_missing"
bad205=dict(b);bad205["values"]=[2];assert check205(a,bad205,record205,pin205)=="held_digest"
print("ACCESS R205: six held.")

def decl206(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record206=decl206("fictional-receipt-evidence-declaration-desk",pin205,pin204);pin206=pin(record206)
def check206(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record206 or digest!=pin206 or pin(record)!=digest:return "held_scope"
    return check205(a,b,record205,pin205)
assert check206(a,b,record206,pin206)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad206=dict(record206);bad206[k]=val;assert check206(a,b,bad206,pin(bad206))=="held_scope"
assert check206(a,b,None,pin206)=="held_missing"
bad206=dict(b);bad206["values"]=[2];assert check206(a,bad206,record206,pin206)=="held_digest"
print("ACCESS R206: six held.")

def revision207(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record207=revision207("fictional-evidence-declaration-revision-desk",pin206,29);pin207=pin(record207)
def check207(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record207 or digest!=pin207 or pin(record)!=digest:return "held_scope"
    return check206(a,b,record206,pin206)
assert check207(a,b,record207,pin207)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",28),("revision",True),("source","wrong")):
    bad207=dict(record207);bad207[k]=val;assert check207(a,b,bad207,pin(bad207))=="held_scope"
assert check207(a,b,None,pin207)=="held_missing"
bad207=dict(b);bad207["values"]=[2];assert check207(a,bad207,record207,pin207)=="held_digest"
print("ACCESS R207: seven held.")

def receipt208(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record208=receipt208("fictional-evidence-declaration-revision-receipt-desk",pin207,pin206);pin208=pin(record208)
def check208(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record208 or digest!=pin208 or pin(record)!=digest:return "held_scope"
    return check207(a,b,record207,pin207)
assert check208(a,b,record208,pin208)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad208=dict(record208);bad208[k]=val;assert check208(a,b,bad208,pin(bad208))=="held_scope"
assert check208(a,b,None,pin208)=="held_missing"
bad208=dict(b);bad208["values"]=[2];assert check208(a,bad208,record208,pin208)=="held_digest"
print("ACCESS R208: six held.")

def evidence209(role,receipt_pin,revision_pin):
    return {"scope":"fictional-independent-declaration-revision-receipt-evidence","role":role,"receipt_digest":receipt_pin,"revision_digest":revision_pin,"source":p["parent_fixture_blob"]}
record209=evidence209("fictional-declaration-revision-receipt-evidence-desk",pin208,pin207);pin209=pin(record209)
def check209(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record209 or digest!=pin209 or pin(record)!=digest:return "held_scope"
    return check208(a,b,record208,pin208)
assert check209(a,b,record209,pin209)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("receipt_digest","wrong"),("revision_digest","wrong"),("source","wrong")):
    bad209=dict(record209);bad209[k]=val;assert check209(a,b,bad209,pin(bad209))=="held_scope"
assert check209(a,b,None,pin209)=="held_missing"
bad209=dict(b);bad209["values"]=[2];assert check209(a,bad209,record209,pin209)=="held_digest"
print("ACCESS R209: six held.")

def decl210(role,evidence_pin,receipt_pin):
    return {"scope":"fictional-independent-receipt-evidence-declaration","role":role,"evidence_digest":evidence_pin,"receipt_digest":receipt_pin,"source":p["parent_fixture_blob"]}
record210=decl210("fictional-receipt-evidence-declaration-desk",pin209,pin208);pin210=pin(record210)
def check210(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record210 or digest!=pin210 or pin(record)!=digest:return "held_scope"
    return check209(a,b,record209,pin209)
assert check210(a,b,record210,pin210)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("evidence_digest","wrong"),("receipt_digest","wrong"),("source","wrong")):
    bad210=dict(record210);bad210[k]=val;assert check210(a,b,bad210,pin(bad210))=="held_scope"
assert check210(a,b,None,pin210)=="held_missing"
bad210=dict(b);bad210["values"]=[2];assert check210(a,bad210,record210,pin210)=="held_digest"
print("ACCESS R210: six held.")

def revision211(role,decl_pin,revision):
    return {"scope":"fictional-independent-evidence-declaration-revision","role":role,"decl_digest":decl_pin,"revision":revision,"source":p["parent_fixture_blob"]}
record211=revision211("fictional-evidence-declaration-revision-desk",pin210,30);pin211=pin(record211)
def check211(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record211 or digest!=pin211 or pin(record)!=digest:return "held_scope"
    return check210(a,b,record210,pin210)
assert check211(a,b,record211,pin211)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("decl_digest","wrong"),("revision",29),("revision",True),("source","wrong")):
    bad211=dict(record211);bad211[k]=val;assert check211(a,b,bad211,pin(bad211))=="held_scope"
assert check211(a,b,None,pin211)=="held_missing"
bad211=dict(b);bad211["values"]=[2];assert check211(a,bad211,record211,pin211)=="held_digest"
print("ACCESS R211: seven held.")

def receipt212(role,revision_pin,decl_pin):
    return {"scope":"fictional-independent-evidence-declaration-revision-receipt","role":role,"revision_digest":revision_pin,"decl_digest":decl_pin,"source":p["parent_fixture_blob"]}
record212=receipt212("fictional-evidence-declaration-revision-receipt-desk",pin211,pin210);pin212=pin(record212)
def check212(a,b,record,digest):
    if record is None:return "held_missing"
    if record!=record212 or digest!=pin212 or pin(record)!=digest:return "held_scope"
    return check211(a,b,record211,pin211)
assert check212(a,b,record212,pin212)==(F(4,10),F(6,10))
for k,val in (("role","requester"),("revision_digest","wrong"),("decl_digest","wrong"),("source","wrong")):
    bad212=dict(record212);bad212[k]=val;assert check212(a,b,bad212,pin(bad212))=="held_scope"
assert check212(a,b,None,pin212)=="held_missing"
bad212=dict(b);bad212["values"]=[2];assert check212(a,bad212,record212,pin212)=="held_digest"
print("ACCESS R212: six held.")
