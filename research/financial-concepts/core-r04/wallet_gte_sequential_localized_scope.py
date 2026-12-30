"""Strict localized sequential marker; no positive joint-state label."""
from wallet_gte_localized_availability import FLAGS,LABELS
METHOD="sequential-local-reads"
LABEL={"en":"Sequential local observations match; simultaneous state not verified","th":"ผลอ่านตามลำดับในเครื่องตรงกัน ยังไม่ได้ยืนยันสถานะพร้อมกัน"}
def localize_sequential(marker,locale):
    valid_lang=type(locale) is str and locale in LABEL
    lang=locale if valid_lang else "en"
    status="hold"
    keys={"status","observation_method","simultaneous_state_verified",*FLAGS}
    if valid_lang and type(marker) is dict and set(marker)==keys and marker["observation_method"]==METHOD and type(marker["status"]) is str and marker["simultaneous_state_verified"] is False and all(marker[k] is False for k in FLAGS):
        if marker["status"] in ("hold","local-evidence-unavailable","local-generation-hold","sequential-local-observations-match"):status=marker["status"]
    label=LABEL[lang] if status=="sequential-local-observations-match" else LABELS[lang][status]
    return dict(locale=lang,status=status,label=label,observation_method=METHOD,simultaneous_state_verified=False,**dict.fromkeys(FLAGS,False))
