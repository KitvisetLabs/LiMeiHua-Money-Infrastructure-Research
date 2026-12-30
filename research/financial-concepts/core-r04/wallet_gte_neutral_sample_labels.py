"""Explicit scope-only public labels; never leak private diagnostics."""
from wallet_gte_trace_receiver_context import render_scoped
from wallet_gte_sample_artifact_validity import render_validated
from wallet_gte_localized_neutral_stage import render
TRACE="trace-only"
VALID="valid-designated-samples"
LABELS={
    "en":{TRACE:"Declared sample trace matches; marker validity not verified.",VALID:"Designated sample markers match and are valid; complete history not verified."},
    "th":{TRACE:"ลำดับตัวอย่างที่ระบุตรงกัน ยังไม่ได้ยืนยันความถูกต้องของตัวบ่งชี้",VALID:"ตัวบ่งชี้ของตัวอย่างที่ระบุตรงกันและผ่านการตรวจ ยังไม่ได้ยืนยันประวัติทั้งหมด"}
}
def public_sample(raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,locale):
    hold=render(None,locale)
    if type(mode) is not str or mode not in (TRACE,VALID) or type(expected_mode) is not str or expected_mode!=mode or type(locale) is not str or locale not in LABELS:
        return hold
    if mode==TRACE:
        result=render_scoped(rows,coverage,count,digest,purpose,version,receiver_pin,locale)
    else:
        result=render_validated(raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,locale)
    if result["status"]!="sequential-local-observations-match":
        return hold
    return dict(result,label=LABELS[locale][mode],sample_review_scope=mode)
