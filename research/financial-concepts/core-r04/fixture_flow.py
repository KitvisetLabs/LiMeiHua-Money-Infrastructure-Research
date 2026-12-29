"""Offline synthetic integration of proof context, calendar, storage and draft status view."""
from datetime import date
from proof_context_gate import Context,Evidence
from migration_period import derive_period,reserve_v2
from status_view import view

def evaluate(db,*,expected,assertions,proof_id,day,cadence,start,end,consent,provider_state,language):
    def result(state,status):
        return {"state":state,"view":view(status,language),"actual_identity_verified":False,
                "real_transaction_authorized":False}
    if consent is not True:
        return result("no-consent","no-consent")
    if provider_state!="fixture-available":
        return result("evidence-unavailable","evidence-unavailable")
    if not isinstance(expected,Context) or expected.schema!="v2" or expected.environment!="synthetic" or expected.network!="fixture-network":
        return result("unsupported-policy","context-or-expiry")
    if not isinstance(proof_id,str) or type(day) is not date:
        return result("invalid-request","invalid-request")
    try:period=derive_period(cadence,start,end,day)
    except ValueError:return result("outside-window-or-policy","context-or-expiry")
    if expected.period!=period:
        return result("period-policy-mismatch","context-or-expiry")
    e=assertions.get(proof_id)
    if not isinstance(e,Evidence) or e.assertion!="synthetic-asserted" or e.proof_fixture!=proof_id:
        return result("unverified","unverified")
    if e.context!=expected or type(e.expires) is not date or e.expires<day:
        return result("context-or-expiry","context-or-expiry")
    status=reserve_v2(db,campaign=expected.campaign,cadence=cadence,start=start,end=end,day=day,
      asserted_period=period,subject=e.subject_fixture,proof=proof_id,context_version=expected.schema)
    mapped={"reserved-fixture":"reserved-fixture","duplicate":"duplicate","schema-unavailable":"evidence-unavailable",
      "unverified-context":"unverified","outside-window-or-policy":"context-or-expiry","wrong-period":"context-or-expiry"}
    return result(status,mapped[status])
