"""Synthetic current-state report. No continuity claim is available."""
from wallet_gte_durable_mode_generation import render_generated
from wallet_gte_localized_neutral_stage import render
CURRENT="current-designated-samples"
LABEL={"en":"Current designated samples match; uninterrupted history not verified.","th":"ตัวอย่างปัจจุบันที่ระบุตรงกัน ยังไม่ได้ยืนยันความต่อเนื่องของประวัติ"}
def render_current(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,continuity_scope,expected_scope,locale):
    hold=dict(render(None,locale),continuity_verified=False)
    if type(continuity_scope) is not str or continuity_scope!=CURRENT or type(expected_scope) is not str or expected_scope!=CURRENT or type(locale) is not str or locale not in LABEL:return hold
    current=render_generated(path,expected_generation,expected_digest,raws,rows,coverage,count,digest,purpose,version,receiver_pin,validity_scope,validity_pin,mode,locale)
    if current["status"]!="sequential-local-observations-match":return hold
    return dict(current,label=LABEL[locale],continuity_verified=False)
