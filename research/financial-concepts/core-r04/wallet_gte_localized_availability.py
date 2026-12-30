"""Offline neutral static labels, not authority or translation validation."""
FLAGS=("global_current_verified","financial_authority","recipient_authenticated","model_executed","rights_verified","artifact_bytes_verified")
LABELS={
 "en":{"hold":"Evidence review pending","local-evidence-unavailable":"Local evidence unavailable","local-generation-hold":"Local observations require review","local-observations-match":"Local observations match in this fixture"},
 "th":{"hold":"รอตรวจสอบหลักฐาน","local-evidence-unavailable":"ไม่พบหลักฐานในเครื่องสำหรับการตรวจนี้","local-generation-hold":"ข้อมูลที่สังเกตในเครื่องต้องตรวจสอบเพิ่มเติม","local-observations-match":"ข้อมูลที่สังเกตในเครื่องตรงกันในชุดทดสอบนี้"}}
def localized_availability(marker,locale):
    valid_locale=type(locale) is str and locale in LABELS
    lang=locale if valid_locale else "en"
    status="hold"
    if valid_locale and type(marker) is dict and set(marker)=={"status",*FLAGS} and type(marker["status"]) is str and marker["status"] in LABELS[lang] and all(marker[k] is False for k in FLAGS):
        status=marker["status"]
    return dict(locale=lang,status=status,label=LABELS[lang][status],**dict.fromkeys(FLAGS,False))
