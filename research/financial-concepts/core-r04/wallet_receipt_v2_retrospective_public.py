"""Retrospective generated fixture result only: no current-state or authority claim."""
from wallet_receipt_v2_rechecked_capture import rechecked_capture_public
MESSAGES={"en":"Previously sampled local synthetic match. Current state unverified; no authority.","th":"หลักฐานทดสอบในเครื่องตรงกัน ณ เวลาที่ตรวจครั้งก่อน สถานะปัจจุบันยังไม่ยืนยัน ไม่มีการอนุมัติ"}
def retrospective_public(first,second,**kwargs):
    out=rechecked_capture_public(first,second,**kwargs)
    if out["category"]=="local-only":
        out["category"]="past-local-only"
        out["message"]=MESSAGES[out["locale"]]
    out["current_state_verified"]=False
    return out
