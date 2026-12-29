"""Fixed original synthetic commitment, not a real signature or archival guarantee."""
from wallet_receipt_expected_digest import expected_history_review
# Independently declared known fixture: one record, not derived from received observations.
_EXPECTED="a0ef99a6a8109a938f1cc17f108e6ad3a743416f2b33d94dd27532e27a7cd6bd"
def fixed_fixture_review(r,history,sequence,*,coverage):
    return expected_history_review(r,"fixture-wallet","TEST","fixture-context",history,sequence,coverage=coverage,expected_digest=_EXPECTED)
