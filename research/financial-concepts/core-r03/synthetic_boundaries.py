"""Synthetic, offline eligibility and locale reference. No identity provider or payment API."""
import datetime as dt
import re
import sqlite3

CADENCES={"once","daily","weekly","biweekly","monthly"}

def check_id(x):
    return isinstance(x,str) and bool(x) and len(x)<=128 and x.strip()==x

def period_key(cadence,start,day):
    if cadence not in CADENCES or type(start) is not dt.date or type(day) is not dt.date or day<start:
        raise ValueError("invalid cadence or date")
    if cadence=="once": return "once"
    if cadence=="daily": return day.isoformat()
    if cadence in ("weekly","biweekly"):
        interval=7 if cadence=="weekly" else 14
        return f"{cadence}:{(start+dt.timedelta(days=((day-start).days//interval)*interval)).isoformat()}"
    return day.strftime("%Y-%m")

class ClaimRegister:
    """Reserve a synthetic entitlement only; actual proof cryptography and transfers absent."""
    def __init__(self,assertions,campaigns):
        self.assertions=dict(assertions)
        self.campaigns=dict(campaigns)
        self.db=sqlite3.connect(":memory:",isolation_level=None)
        self.db.execute("""CREATE TABLE reservation(
          campaign TEXT NOT NULL, period TEXT NOT NULL, subject TEXT NOT NULL,
          PRIMARY KEY(campaign,period,subject))""")
    def close(self):
        self.db.close()
    def claim(self,campaign,proof_id,wallet_label,day):
        # Wallet label intentionally does not determine eligibility or uniqueness.
        if not all(check_id(x) for x in (campaign,proof_id,wallet_label)) or type(day) is not dt.date:
            return "invalid-request"
        c=self.campaigns.get(campaign)
        if not isinstance(c,dict) or c.get("synthetic") is not True or c.get("cadence") not in CADENCES or type(c.get("start")) is not dt.date or type(c.get("end")) is not dt.date or c["end"]<c["start"]:
            return "unknown-campaign"
        if day<c["start"] or day>c["end"]:
            return "outside-window"
        a=self.assertions.get(proof_id)
        # Only a preloaded synthetic fixture assertion is consulted, never a caller's flag.
        if not isinstance(a,dict) or a.get("synthetic") is not True or a.get("asserted_verified") is not True or not check_id(a.get("subject")) or type(a.get("not_before")) is not dt.date or type(a.get("expires")) is not dt.date or a["expires"]<a["not_before"]:
            return "unverified-fixture"
        if a.get("campaign")!=campaign or day<a["not_before"] or day>a["expires"]:
            return "proof-scope-or-time"
        period=period_key(c["cadence"],c["start"],day)
        if a.get("period")!=period:
            return "proof-scope-or-time"
        self.db.execute("BEGIN IMMEDIATE")
        try:
            cur=self.db.execute("INSERT OR IGNORE INTO reservation VALUES(?,?,?)",(campaign,period,a["subject"]))
            result="reserved-synthetic" if cur.rowcount==1 else "duplicate-period"
            self.db.execute("COMMIT")
            return result
        except BaseException:
            if self.db.in_transaction:self.db.execute("ROLLBACK")
            raise
    def count(self):
        return self.db.execute("SELECT count(*) FROM reservation").fetchone()[0]

DRAFT_MESSAGES={
 "en":{"continue":"Continue","proof_missing":"Eligibility evidence missing","reserved":"Synthetic reservation only"},
 "th":{"continue":"ดำเนินการต่อ","proof_missing":"ยังไม่มีหลักฐานสิทธิ์"}
}

def normalize_locale(x):
    if not isinstance(x,str):return None
    t=x.replace("_","-").lower()
    return t if re.fullmatch(r"[a-z]{2,3}(?:-[a-z0-9]{2,8})*",t) else None

def resolve_locale(device_locale,manual_locale=None,available=None,default="en"):
    available=set(DRAFT_MESSAGES if available is None else available)
    if default not in available:raise ValueError("default locale not available")
    source="manual" if manual_locale is not None else "device"
    requested=normalize_locale(manual_locale if manual_locale is not None else device_locale)
    if requested in available:return {"locale":requested,"source":source,"fallback":False}
    language=requested.split("-")[0] if requested else None
    if language in available:return {"locale":language,"source":source,"fallback":True}
    return {"locale":default,"source":source,"fallback":True}

def message(key,locale,default="en"):
    if key in DRAFT_MESSAGES.get(locale,{}):
        return {"text":DRAFT_MESSAGES[locale][key],"locale":locale,"fallback":False}
    if key in DRAFT_MESSAGES[default]:
        return {"text":DRAFT_MESSAGES[default][key],"locale":default,"fallback":True}
    return {"text":None,"locale":None,"fallback":True}
