"""Synthetic current evidence label; marker class does not imply uninterrupted history."""
from wallet_gte_continuity_unavailable import CURRENT,render_current
from wallet_gte_neutral_sample_labels import TRACE,VALID
from wallet_gte_localized_neutral_stage import render

LABELS={
    "en":{TRACE:"Current declared trace matches; marker validity and uninterrupted history not verified.",VALID:"Current designated markers match and are valid; uninterrupted history not verified."},
    "th":{TRACE:"ลำดับตัวอย่างปัจจุบันที่ระบุตรงกัน ยังไม่ได้ยืนยันตัวบ่งชี้หรือความต่อเนื่องของประวัติ",VALID:"ตัวบ่งชี้ตัวอย่างปัจจุบันที่ระบุตรงกันและผ่านการตรวจ ยังไม่ได้ยืนยันความต่อเนื่องของประวัติ"}
}
def render_evidence(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,expected_mode,continuity_scope,expected_scope,locale):
    hold=dict(render(None,locale),continuity_verified=False)
    if type(mode) is not str or mode not in (TRACE,VALID) or type(expected_mode) is not str or expected_mode!=mode or type(locale) is not str or locale not in LABELS:
        return hold
    current=render_current(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,continuity_scope,expected_scope,locale)
    if current["status"]!="sequential-local-observations-match" or current.get("sample_review_scope")!=mode:
        return hold
    return dict(current,label=LABELS[locale][mode],marker_validity_verified=(mode==VALID))
