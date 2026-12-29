"""Neutral offline aggregate review rendering; no raw row data or count display."""
from locale_catalog import resolve_locale
_REQUIRED={"state","scope","rows_scanned","malformed_rows","legacy_rows","real_transfer","identity_verified","retry_authorized"}
_LABELS={
 "en":{"invalid-limit":"Review scan limit.","schema-unavailable":"Review storage structure.","unavailable":"Review storage availability.","incomplete":"Review incomplete scan.","review":"Review fixture conditions.","fixture-shape-consistent":"Fixture structure consistent in scanned snapshot only.","empty-fixture-store":"No fixture rows in this snapshot."},
 "th":{"invalid-limit":"ตรวจสอบขอบเขตการสแกน","schema-unavailable":"ตรวจสอบโครงสร้างข้อมูล","unavailable":"ตรวจสอบการเข้าถึงข้อมูล","incomplete":"ตรวจสอบการสแกนที่ไม่ครบ","review":"ตรวจสอบเงื่อนไขข้อมูลทดสอบ","fixture-shape-consistent":"โครงสร้างข้อมูลทดสอบสอดคล้องกันเฉพาะภาพข้อมูลที่สแกน","empty-fixture-store":"ไม่พบแถวข้อมูลทดสอบในภาพข้อมูลนี้"}}
def render_store_status(result,locale=None):
    lang,fallback=resolve_locale(locale)
    state="unavailable"
    if type(result) is dict and set(result)==_REQUIRED:
        s=result["state"];scope=result["scope"];n,b,l=(result[k] for k in ("rows_scanned","malformed_rows","legacy_rows"))
        if (type(s) is str and s in _LABELS[lang] and type(scope) is str and
            scope in ("unavailable","owned-read-snapshot","caller-transaction") and
            all(type(x) is int for x in (n,b,l)) and 0<=b<=n<=10000 and 0<=l<=n and
            all(result[k] is False for k in ("real_transfer","identity_verified","retry_authorized"))):
            valid=(
                (s in ("invalid-limit","unavailable") and scope=="unavailable" and n==b==l==0) or
                (s=="schema-unavailable" and scope!="unavailable" and n==b==l==0) or
                (s=="incomplete" and scope!="unavailable" and n>0) or
                (s=="review" and scope!="unavailable" and (scope=="caller-transaction" or b>0 or l>0)) or
                (s=="empty-fixture-store" and scope=="owned-read-snapshot" and n==b==l==0) or
                (s=="fixture-shape-consistent" and scope=="owned-read-snapshot" and n>0 and b==l==0))
            if valid:state=s
    return {"state":state,"locale":lang,"fallback":fallback,"label":_LABELS[lang][state],
            "real_transfer":False,"identity_verified":False,"retry_authorized":False}
