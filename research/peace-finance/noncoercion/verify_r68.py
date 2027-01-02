from pathlib import Path
from hashlib import sha1,sha256
import json
here=Path(__file__).parent
p=json.loads((here/"r68_fixture.json").read_text())
raw=(here/"r67_fixture.json").read_bytes()
assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==p["parent_fixture_blob"]
assert p["actual_people"]==0 and p["actual_funds"] is p["actual_authority"] is p["empirical_peace"] is None
prior=json.loads(raw)["request"];base=p["request"]
assert prior["revision"]==base["revision"]==18 and prior["consent"]==base["consent"]=="withdrawn"
def enc(c):return json.dumps(c,sort_keys=True,separators=(",",":")).encode()
def digest(c):return sha256(enc(c)).hexdigest()
wanted=dict(base,revision18_digest=digest(prior));want=digest(wanted)
def check(c,pin):
    if type(c) is not dict or set(c)!=set(wanted) or digest(c)!=pin:return "held_scope"
    if c["service_preserved"] is not True or type(c["review_hours"]) is not int or c["review_hours"]!=48:return "held_restriction"
    if (c["revision18_receipt_role"],c["revision18_role"],c["revision17_declaration_role"],c["revision17_evidence_role"],c["revision17_receipt_role"],c["revision17_role"],c["revision16_declaration_role"],c["revision16_evidence_role"],c["revision16_receipt_role"],c["revision16_role"],c["revision15_declaration_role"],c["revision15_evidence_role"],c["revision15_receipt_role"],c["revision15_role"],c["revision14_declaration_role"],c["revision14_evidence_role"],c["revision14_receipt_role"],c["revision14_role"],c["revision13_declaration_role"],c["revision13_evidence_role"],c["revision13_receipt_role"],c["revision13_role"],c["revision12_declaration_role"],c["revision12_evidence_role"],c["revision12_receipt_role"],c["revision12_role"],c["revision11_declaration_role"],c["revision11_evidence_role"],c["revision11_receipt_role"],c["revision11_role"],c["revision10_declaration_role"],c["revision10_evidence_role"],c["revision10_receipt_role"],c["revision10_role"],c["revision9_declaration_role"],c["revision9_evidence_role"],c["revision9_receipt_role"],c["revision9_role"],c["revision8_declaration_role"],c["revision8_evidence_role"],c["revision8_receipt_role"],c["revision8_role"],c["revision7_declaration_role"],c["revision7_evidence_role"],c["revision7_receipt_role"],c["revision7_role"],c["new_revision_declaration_role"],c["new_revision_evidence_role"],c["new_revision_receipt_role"],c["new_revision_role"],c["final_revision_declaration_role"],c["final_revision_evidence_role"],c["final_revision_receipt_role"],c["final_revision_role"],c["next_revision_declaration_role"],c["next_revision_evidence_role"],c["next_revision_receipt_role"],c["next_revision_role"],c["revision_declaration_role"],c["revision_evidence_role"],c["revision_receipt_role"],c["revision_role"],c["declaration_role"],c["evidence_role"],c["receipt_role"],c["review_role"])!=("review-BO","review-BN","review-BM","review-BL","review-BK","review-BJ","review-BI","review-BH","review-BG","review-BF","review-BE","review-BD","review-BC","review-BB","review-BA","review-AZ","review-AY","review-AX","review-AW","review-AV","review-AU","review-AT","review-AS","review-AR","review-AQ","review-AP","review-AO","review-AN","review-AM","review-AL","review-AK","review-AJ","review-AI","review-AH","review-AG","review-AF","review-AE","review-AD","review-AC","review-AB","review-AA","review-Z","review-Y","review-X","review-W","review-V","review-U","review-T","review-S","review-R","review-Q","review-P","review-O","review-N","review-M","review-L","review-K","review-J","review-I","review-H","review-G","review-F","review-E","review-D","protected-intake","review-C") or c["visible_fields"]!=["case_id","revision","withdrawal_received"]:return "held_privacy"
    if type(c["revision"]) is not int or c["revision"]!=18 or c["case_id"]!="toy-r03" or c["consent"]!="withdrawn" or c["actual_notice_sent"] is not None or c["revision18_digest"]!=digest(prior) or pin!=want:return "held_scope"
    return "matched_synthetic_only"
assert check(wanted,want)=="matched_synthetic_only"
for key,value,expected in (("revision",4,"held_scope"),("revision",True,"held_scope"),("consent","silence","held_scope"),("revision18_digest","wrong","held_scope"),("revision18_receipt_role","review-BN","held_privacy"),("revision18_receipt_role","decision-A","held_privacy"),("revision18_receipt_role","review-C","held_privacy"),("visible_fields",["case_id","revision","withdrawal_received","complaint_text"],"held_privacy"),("service_preserved",False,"held_restriction"),("review_hours",72,"held_restriction"),("actual_notice_sent",True,"held_scope")):
    c=dict(wanted);c[key]=value;assert check(c,digest(c))==expected
assert check(wanted,"wrong")=="held_scope"
print("NONCOERCION R68: independent withdrawal revision18 receipt, twelve held, fictional.")
