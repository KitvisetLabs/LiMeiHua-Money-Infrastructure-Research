"""Coverage-qualified synthetic chronology; no trusted archive or real authority."""
from wallet_receipt_chronology import chronological_review
def complete_history_review(r,wallet,asset,context,history,sequence,*,coverage):
    if type(coverage) is not str or coverage not in ("synthetic-complete","synthetic-partial","unknown"):return "invalid"
    status=chronological_review(r,wallet,asset,context,history,sequence)
    if status!="fixture-chronology-review-only":return status
    if coverage!="synthetic-complete":return "history-coverage-hold"
    if any(row[0]!=i for i,row in enumerate(history,1)):return "history-coverage-conflict"
    return "fixture-complete-history-review-only"
