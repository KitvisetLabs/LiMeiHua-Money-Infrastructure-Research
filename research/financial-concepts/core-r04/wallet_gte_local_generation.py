"""Independent expected synthetic local generation; not global freshness."""
import sqlite3
from contextlib import closing
from pathlib import Path
from wallet_gte_local_pair_capture import validate_pair
QUERY="SELECT envelope.content,envelope.digest,selection.content,generation.value FROM envelope CROSS JOIN selection CROSS JOIN generation"
def capture_generation(path):
    try:
        with closing(sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
            rows=db.execute(QUERY).fetchall()
            return rows[0] if len(rows)==1 else None
    except (sqlite3.Error,ValueError,TypeError,OSError):return None
def validate_generation(row,expected_generation,expected_envelope):
    out=dict(category="hold",local_generation_match=False,global_current_verified=False,financial_authority=False,recipient_authenticated=False,model_executed=False,rights_verified=False,artifact_bytes_verified=False)
    if type(expected_generation) is not int or expected_generation<1 or type(row) is not tuple or len(row)!=4 or type(row[3]) is not int or row[3]!=expected_generation:return out
    if validate_pair(row[:3],expected_envelope)["category"]=="local-pair-capture-match":out.update(category="local-generation-match",local_generation_match=True)
    return out
