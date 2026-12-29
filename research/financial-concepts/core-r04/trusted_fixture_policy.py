"""Offline synthetic trusted-policy fingerprint and database-failure boundary."""
from dataclasses import dataclass,asdict
from datetime import date
import hashlib,json,sqlite3
from fixture_flow import evaluate
from proof_context_gate import Context
from migration_period import derive_period
from status_view import view

@dataclass(frozen=True)
class Policy:
    campaign:str
    schema:str
    cadence:str
    start:date
    end:date
    network:str
    environment:str
    credential:str
    action:str

def fingerprint(policy):
    # Local integrity check only. Not a signature or authentication of policy origin.
    if not isinstance(policy,Policy) or type(policy.start) is not date or type(policy.end) is not date:
        raise ValueError("invalid policy")
    fields=asdict(policy);fields["start"]=policy.start.isoformat();fields["end"]=policy.end.isoformat()
    return hashlib.sha256(json.dumps(fields,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(db,*,policy,reviewed_fixture_digest,assertions,proof_id,day,consent,provider_state,language):
    def rejected(state,status="context-or-expiry"):
        return {"state":state,"view":view(status,language),"actual_identity_verified":False,"real_transaction_authorized":False}
    if consent is not True:return rejected("no-consent","no-consent")
    try:
        if fingerprint(policy)!=reviewed_fixture_digest: return rejected("policy-fingerprint-mismatch")
        period=derive_period(policy.cadence,policy.start,policy.end,day)
    except (ValueError,TypeError):return rejected("invalid-policy-or-window")
    expected=Context(policy.schema,policy.network,policy.environment,policy.credential,policy.action,period,policy.campaign)
    try:
        return evaluate(db,expected=expected,assertions=assertions,proof_id=proof_id,day=day,
            cadence=policy.cadence,start=policy.start,end=policy.end,consent=consent,
            provider_state=provider_state,language=language)
    except sqlite3.Error:
        # A DB error does not establish whether a commit happened; never imply success or automatic retry.
        try:db.rollback()
        except sqlite3.Error:pass
        result=rejected("storage-uncertain","evidence-unavailable")
        result["view"]["retry"]=False
        result["reconcile_before_retry"]=True
        return result
