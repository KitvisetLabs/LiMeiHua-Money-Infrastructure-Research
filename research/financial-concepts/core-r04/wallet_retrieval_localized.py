"""Synthetic localized labels only, not usability or current financial verification."""
STATUS={
 "en":{"local-fixture-match":"Synthetic record matched","declared-unavailable":"Declared unavailable","hold":"Evidence on hold"},
 "th":{"local-fixture-match":"พบข้อมูลจำลองตรงกัน","declared-unavailable":"ระบุว่าไม่มีข้อมูล","hold":"รอตรวจสอบหลักฐาน"}
}
OBS={
 "en":{"historical-capture":"Past captured record","local-read-at-observation":"Local read at observation","unavailable-read":"Read unavailable"},
 "th":{"historical-capture":"บันทึกที่เก็บไว้ก่อนหน้า","local-read-at-observation":"อ่านจากเครื่อง ณ เวลาตรวจ","unavailable-read":"ไม่สามารถอ่านได้"}
}
NOTICE={"en":"No current-state verification, model run, or financial authority.","th":"ไม่ได้ยืนยันสถานะปัจจุบัน ไม่ได้รันโมเดล และไม่มีอำนาจทางการเงิน"}
def localized(marker,locale):
    hold=dict(status="hold",observation="unavailable-read",financial_authority=False,model_executed=False,current_state_verified=False)
    if type(locale) is not str or locale not in STATUS:locale="en";marker=hold
    if type(marker) is not dict or set(marker)!=set(hold) or type(marker.get("status")) is not str or marker["status"] not in STATUS[locale] or type(marker.get("observation")) is not str or marker["observation"] not in OBS[locale] or any(marker[k] is not False for k in ("financial_authority","model_executed","current_state_verified")):marker=hold
    if marker["observation"]=="unavailable-read" and marker["status"]!="hold":marker=hold
    return dict(locale=locale,status_label=STATUS[locale][marker["status"]],observation_label=OBS[locale][marker["observation"]],notice=NOTICE[locale],financial_authority=False,model_executed=False,current_state_verified=False)
