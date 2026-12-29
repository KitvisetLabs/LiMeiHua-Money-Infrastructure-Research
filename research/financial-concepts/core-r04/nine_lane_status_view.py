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
def resolve_locale(raw):
    """Small offline catalog with explicit known locale aliases; no universal language claim."""
    aliases={"th":"th","th-th":"th","en":"en","en-us":"en","en-gb":"en"}
    if not isinstance(raw,str):return "en",True
    locale=aliases.get(raw.lower())
    return (locale,False) if locale else ("en",True)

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
    locale,fallback=resolve_locale(raw)
    return {"category":kind,"locale":locale,"fallback":fallback,
            "message":MESSAGES[locale][kind],"can_exit":True,"can_retry":False,
            "actual_authorized":False,"translation_reviewed":False}

def render_claim_evidence(lane,evidence,device_language,manual_language=None):
    """Adapt local synthetic reconciliation envelope; never infer real payment/identity."""
    def output(state,scope="unavailable",claim_state=None):
        result=render(lane,state,device_language,manual_language)
        result["evidence_scope"]=scope
        result["claim_state"]=claim_state
        from fixture_reconciliation import MESSAGES as CLAIM_MESSAGES
        result["detail_message"]=CLAIM_MESSAGES[result["locale"]][claim_state] if claim_state in CLAIM_MESSAGES["en"] else result["message"]
        return result
    if lane not in ("05","08") or not isinstance(evidence,dict):
        return output(None)
    if any(evidence.get(k) is not False for k in ("retry_authorized","real_transfer","identity_verified")) or evidence.get("can_exit") is not True:
        return output(None)
    state=evidence.get("state")
    scope=evidence.get("evidence_scope")
    if not isinstance(state,str) or not isinstance(scope,str):
        return output(None)
    if scope not in ("caller-transaction","owned-read-snapshot","unavailable"):
        return output(None)
    if state=="observed-fixture" and scope=="owned-read-snapshot":
        return output(POSITIVE[lane],scope,state)
    if state=="unavailable":
        return output("unknown-review",scope,state)
    if state=="invalid-context":
        return output("unknown-review",scope,state) if scope=="unavailable" else output(None)
    if scope=="unavailable":
        return output(None)
    if state=="provisional-fixture" and scope!="caller-transaction":
        return output(None)
    if state in ("observed-fixture","provisional-fixture","legacy-context","not-observed","subject-period-conflict","proof-conflict"):
        return output("unknown-review",scope,"provisional-fixture" if state=="observed-fixture" else state)
    return output(None)

def reconcile_claim_view(db,*,lane,campaign,period,subject,proof,device_language,manual_language=None):
    """Fresh local fixture read; no prior envelope or caller-provided status accepted."""
    if lane not in ("05","08"):
        return render_claim_evidence(lane,None,device_language,manual_language)
    from fixture_reconciliation import reconcile
    evidence=reconcile(db,campaign=campaign,period=period,subject=subject,proof=proof,language=device_language)
    return render_claim_evidence(lane,evidence,device_language,manual_language)
