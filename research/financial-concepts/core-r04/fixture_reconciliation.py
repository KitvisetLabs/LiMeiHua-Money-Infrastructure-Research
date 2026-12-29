"""Read-only synthetic reconciliation after uncertain storage outcome; no retry or transfer."""
import sqlite3
from fixture_claim_keys import fixture_claim_keys,fixture_period_key
from locale_catalog import resolve_locale
from migration_period import schema_valid

MESSAGES={
"en":{"observed-fixture":"Test reservation is recorded. No money sent.",
"not-observed":"No matching test reservation was found. Review before retrying.",
"subject-period-conflict":"A different test reservation exists for this period. Review required.",
"proof-conflict":"The test proof is already associated with another reservation. Review required.",
"unavailable":"Cannot check test reservation storage now. Review before retrying.",
"legacy-context":"Older test reservation requires review. No money sent.",
"provisional-fixture":"Test reservation is visible in an open caller transaction. Review after it ends.",
"invalid-context":"Test reservation reference is not valid."},
"th":{"observed-fixture":"พบบันทึกสิทธิ์ทดสอบ ยังไม่มีการส่งเงิน",
"not-observed":"ไม่พบบันทึกสิทธิ์ทดสอบที่ตรงกัน โปรดตรวจสอบก่อนลองใหม่",
"subject-period-conflict":"พบบันทึกสิทธิ์ทดสอบอื่นในรอบนี้ ต้องตรวจสอบ",
"proof-conflict":"หลักฐานทดสอบเชื่อมกับบันทึกอื่นแล้ว ต้องตรวจสอบ",
"unavailable":"ยังตรวจสอบที่เก็บบันทึกทดสอบไม่ได้ โปรดตรวจสอบก่อนลองใหม่",
"legacy-context":"บันทึกสิทธิ์ทดสอบรุ่นเก่าต้องตรวจสอบ ยังไม่มีการส่งเงิน",
"provisional-fixture":"พบบันทึกสิทธิ์ทดสอบในธุรกรรมที่ยังเปิดอยู่ โปรดตรวจสอบอีกครั้งเมื่อธุรกรรมสิ้นสุด",
"invalid-context":"ข้อมูลอ้างอิงสิทธิ์ทดสอบไม่ถูกต้อง"}}

def _snapshot_rows(db,campaign,period,subject,proof):
    """Own only an explicitly opened read transaction; preserve caller's transaction."""
    owned=not db.in_transaction
    if owned:db.execute("BEGIN")
    try:
        if not schema_valid(db,2):return None
        return db.execute("""SELECT campaign,period,subject,proof,context_version FROM fixture_claims
         WHERE (campaign=? AND period=? AND subject=?) OR proof=?""",(campaign,period,subject,proof)).fetchall()
    finally:
        if owned:db.rollback()

def reconcile(db,*,campaign,period,subject,proof,language):
    locale,fallback=resolve_locale(language)
    scope="unavailable"
    def result(state):
        return {"state":state,"message":MESSAGES[locale][state],"locale":locale,"fallback":fallback,
                "evidence_scope":scope,"retry_authorized":False,"real_transfer":False,"identity_verified":False,"can_exit":True}
    if not fixture_period_key(period) or not fixture_claim_keys(campaign,subject,proof):
        return result("invalid-context")
    try:
        scope="caller-transaction" if db.in_transaction else "owned-read-snapshot"
        rows=_snapshot_rows(db,campaign,period,subject,proof)
        if rows is None:return result("unavailable")
    except sqlite3.Error:return result("unavailable")
    if any(row[4] not in ("v1","v2") or not fixture_claim_keys(row[0],row[2],row[3]) or not fixture_period_key(row[1]) for row in rows):return result("unavailable")
    if (campaign,period,subject,proof,"v1") in rows:return result("legacy-context")
    if (campaign,period,subject,proof,"v2") in rows:return result("provisional-fixture" if scope=="caller-transaction" else "observed-fixture")
    if any(row[3]==proof for row in rows):return result("proof-conflict")
    if rows:return result("subject-period-conflict")
    return result("not-observed")
