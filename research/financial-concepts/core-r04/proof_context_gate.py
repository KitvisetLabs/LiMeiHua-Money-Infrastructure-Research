"""Synthetic proof context gate only. No identity, signature, provider or payment implementation."""
from dataclasses import dataclass
import datetime as dt
import sqlite3

@dataclass(frozen=True)
class Context:
    schema: str
    network: str
    environment: str
    credential: str
    action: str
    period: str
    campaign: str

@dataclass(frozen=True)
class Evidence:
    context: Context
    subject_fixture: str
    proof_fixture: str
    expires: dt.date
    assertion: str

class FixtureGate:
    def __init__(self, expected, assertions, db_path=":memory:"):
        if not isinstance(expected, Context) or expected.environment != "synthetic" or expected.network != "fixture-network":
            raise ValueError("synthetic context only")
        self.expected = expected
        self._assertions = dict(assertions)
        self.db = sqlite3.connect(db_path)
        self.db.execute("""CREATE TABLE IF NOT EXISTS fixture_claims(
            campaign TEXT, period TEXT, subject TEXT, proof TEXT UNIQUE,
            PRIMARY KEY(campaign,period,subject))""")
        self.db.commit()
    def close(self):
        self.db.close()
    def reserve(self, proof_id, day, *, provider_state, consent):
        # Abstention and unknown evidence remain different states. Nothing transfers value.
        if consent is not True:
            return "no-consent"
        if provider_state != "fixture-available":
            return "evidence-unavailable"
        if type(day) is not dt.date or not isinstance(proof_id, str):
            return "invalid-request"
        e = self._assertions.get(proof_id)
        if not isinstance(e, Evidence) or e.assertion != "synthetic-asserted":
            return "unverified"
        if e.context != self.expected or type(e.expires) is not dt.date or e.expires < day:
            return "context-or-expiry"
        if (not isinstance(e.proof_fixture, str) or not isinstance(e.subject_fixture, str)
            or e.proof_fixture != proof_id or not e.proof_fixture.startswith("proof-fixture-")
            or not e.subject_fixture.startswith("subject-fixture-")):
            return "unverified"
        with self.db:
            cur = self.db.execute("INSERT OR IGNORE INTO fixture_claims VALUES(?,?,?,?)",
             (self.expected.campaign,self.expected.period,e.subject_fixture,e.proof_fixture))
            return "reserved-fixture" if cur.rowcount == 1 else "duplicate"
    def count(self):
        return self.db.execute("SELECT count(*) FROM fixture_claims").fetchone()[0]
