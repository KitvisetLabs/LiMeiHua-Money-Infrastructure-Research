"""Public scope distinguishes sequential review from unavailable joint observation."""
from wallet_receipt_window_content import window_content_panel
from wallet_receipt_versioned_panel import render_versioned_status
def scoped_window_panel(r,history,n,*,coverage,manifest_bytes,witness_bytes,clock_bytes,fixture_path,anchor_path,origin_evidence,claimed_pins,window_bytes,requested_scope,locale=None):
    def hold():return render_versioned_status({"state":"freshness-hold","real_transfer":False,"credit_authorized":False,"identity_verified":False,"retry_authorized":False},locale)
    if type(requested_scope) is not str or requested_scope!="synthetic-sequential-review":
        answer=hold()
    else:
        answer=window_content_panel(r,history,n,coverage=coverage,manifest_bytes=manifest_bytes,witness_bytes=witness_bytes,clock_bytes=clock_bytes,fixture_path=fixture_path,anchor_path=anchor_path,origin_evidence=origin_evidence,claimed_pins=claimed_pins,window_bytes=window_bytes,locale=locale)
    if answer["category"]=="review":
        answer["message"]={"en":"Sequential synthetic evidence only. Simultaneous state unavailable. No authority.","th":"หลักฐานทดสอบตามลำดับเท่านั้น ไม่ทราบสถานะพร้อมกัน ไม่มีการอนุมัติ"}[answer["locale"]]
    answer["simultaneous_state_verified"]=False
    return answer
