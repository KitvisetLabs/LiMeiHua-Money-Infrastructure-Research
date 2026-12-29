"""Offline draft locale status visibility, never a provider or payment UI."""
MESSAGES={
"en":{"no-consent":"You chose not to continue.","evidence-unavailable":"Evidence is unavailable. Try again later.",
"invalid-request":"Check the request details.","unverified":"Eligibility evidence is not verified.",
"context-or-expiry":"Evidence is expired or does not match this request.",
"reserved-fixture":"Test reservation only. No money sent.","duplicate":"This test request was already recorded."},
"th":{"no-consent":"คุณเลือกไม่ดำเนินการต่อ","evidence-unavailable":"ยังเข้าถึงหลักฐานไม่ได้ โปรดลองใหม่ภายหลัง",
"invalid-request":"ตรวจสอบรายละเอียดคำขอ","unverified":"ยังไม่ได้ยืนยันหลักฐานสิทธิ์",
"context-or-expiry":"หลักฐานหมดอายุหรือไม่ตรงกับคำขอ",
"reserved-fixture":"บันทึกสิทธิ์ทดสอบเท่านั้น ยังไม่มีการส่งเงิน","duplicate":"บันทึกคำขอทดสอบนี้แล้ว"}}
def view(status, language):
    if status not in MESSAGES["en"]:
        raise ValueError("unknown synthetic status")
    locale=language if isinstance(language,str) and language in MESSAGES else "en"
    return {"message":MESSAGES[locale][status],"locale":locale,"fallback":locale!=language,
            "retry":status=="evidence-unavailable","can_exit":True,"real_transfer":False,
            "translation_reviewed":False}
