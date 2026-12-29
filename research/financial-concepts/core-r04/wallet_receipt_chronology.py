"""Original bounded chronology review for synthetic receipt evidence only."""
from wallet_receipt_fixture import _key,_ASSET
from wallet_receipt_scope import scoped_receipt_review
_MAX=1000
def chronological_review(r,wallet,asset,context,history,sequence):
    if type(history) not in (list,tuple) or len(history)>_MAX or type(sequence) is not int or not 1<=sequence<=2**63-1:return "invalid"
    observations=set();last=0
    for row in history:
        if type(row) is not tuple or len(row)!=5:return "invalid"
        n,w,a,c,e=row
        if type(n) is not int or not last<n<=2**63-1 or not all(_key(x) for x in (w,c,e)) or type(a) is not str or not _ASSET.fullmatch(a):return "invalid"
        key=(w,a,c,e)
        if any(x[3]==e for x in observations):return "history-conflict"
        observations.add(key);last=n
    result=scoped_receipt_review(r,wallet,asset,context,observations)
    if result!="fixture-receipt-observed":return result
    if sequence<=last:return "chronology-hold"
    if sequence!=last+1:return "chronology-gap"
    return "fixture-chronology-review-only"
