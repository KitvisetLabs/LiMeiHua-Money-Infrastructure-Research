"""Bounded read-only aggregate audit of synthetic claims; no identifiers returned."""
import sqlite3
from migration_period import schema_valid
from fixture_claim_keys import fixture_claim_keys,fixture_period_key
def audit_fixture_store(db,*,max_rows=1000):
    def report(state,scope="unavailable",scanned=0,malformed=0,legacy=0):
        return {"state":state,"scope":scope,"rows_scanned":scanned,"malformed_rows":malformed,"legacy_rows":legacy,
                "real_transfer":False,"identity_verified":False,"retry_authorized":False}
    if type(max_rows) is not int or not 1<=max_rows<=10000:return report("invalid-limit")
    try:
        owned=not db.in_transaction
        scope="owned-read-snapshot" if owned else "caller-transaction"
        if owned:db.execute("BEGIN")
        try:
            if not schema_valid(db,2):return report("schema-unavailable",scope)
            rows=db.execute("SELECT campaign,period,subject,proof,context_version FROM main.fixture_claims ORDER BY campaign COLLATE BINARY,period COLLATE BINARY,subject COLLATE BINARY LIMIT ?",(max_rows+1,)).fetchall()
            truncated=len(rows)>max_rows;rows=rows[:max_rows]
            bad=sum(not fixture_claim_keys(r[0],r[2],r[3]) or not fixture_period_key(r[1]) or r[4] not in ("v1","v2") for r in rows)
            legacy=sum(r[4]=="v1" for r in rows)
            state="incomplete" if truncated else "review" if bad or legacy or not owned else "fixture-shape-consistent" if rows else "empty-fixture-store"
            return report(state,scope,len(rows),bad,legacy)
        finally:
            if owned:db.rollback()
    except sqlite3.Error:return report("unavailable")
