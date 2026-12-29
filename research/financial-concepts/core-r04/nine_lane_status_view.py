"""Pure nine-lane bilingual status rendering; never authorization."""
POSITIVE={
"01":"fixture-inclusion-asserted","02":"fixture-inclusion-asserted",
"03":"fixture-marker-only","04":"fixture-reconciled","05":"reserved-fixture",
"06":"fixture-receipt-observed","07":"fixture-context-observed",
"08":"fixture-period-candidate","09":"fixture-observed"}
MESSAGES={
"en":{"fixture":"Test evidence only. Nothing was transferred.","review":"Not confirmed. Review the test evidence.","unknown":"Status unavailable. No action taken."},
"th":{"fixture":"เป็นหลักฐานทดสอบเท่านั้น ไม่มีการโอนใด ๆ","review":"ยังไม่ยืนยัน โปรดตรวจสอบหลักฐานทดสอบ","unknown":"ไม่ทราบสถานะ ยังไม่มีการดำเนินการ"}}
REVIEW={"unverified","evidence-unavailable","provider-unavailable","scope-mismatch","context-mismatch","fixture-pending","fixture-reorged","unknown-review","pending-review","consent-required","no-consent","duplicate","explicit-demo-only","adapter-unavailable","conflicting-history","fixture-period-already-observed"}
def render(lane,state,device_language,manual_language=None):
    if not isinstance(lane,str) or lane not in POSITIVE or not isinstance(state,str):
        kind="unknown"
    elif state==POSITIVE[lane]:
        kind="fixture"
    elif state in REVIEW:
        kind="review"
    else:
        kind="unknown"
    raw=manual_language if manual_language is not None else device_language
    locale=raw if isinstance(raw,str) and raw in MESSAGES else "en"
    return {"category":kind,"locale":locale,"fallback":raw!=locale,
            "message":MESSAGES[locale][kind],"can_exit":True,"can_retry":False,
            "actual_authorized":False,"translation_reviewed":False}

def render_claim_evidence(lane,evidence,device_language,manual_language=None):
    """Adapt local synthetic reconciliation envelope; never infer real payment/identity."""
    if lane not in ("05","08") or not isinstance(evidence,dict):
        return render(lane,None,device_language,manual_language)
    if any(evidence.get(k) is not False for k in ("retry_authorized","real_transfer","identity_verified")):
        return render(lane,None,device_language,manual_language)
    state=evidence.get("state")
    scope=evidence.get("evidence_scope")
    if state=="observed-fixture" and scope=="owned-read-snapshot":
        state=POSITIVE[lane]
    elif state in ("observed-fixture","provisional-fixture","legacy-context","not-observed","subject-period-conflict","proof-conflict","unavailable","invalid-context"):
        state="unknown-review"
    else:
        state=None
    return render(lane,state,device_language,manual_language)
