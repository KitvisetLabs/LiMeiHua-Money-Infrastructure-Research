"""Single SQLite read of four synthetic domains; no outside/global current claim."""
from wallet_gte_versioned_anchor import RAW as ANCHOR_RAW,context_for
from wallet_gte_selector_content import RAW as SELECTOR_RAW
from wallet_gte_durable_declaration import RAW as DECLARATION_RAW
from wallet_gte_anchor_content import digest_text
from wallet_gte_local_pair_capture import validate_pair
from wallet_gte_localized_availability import FLAGS
QUERY="SELECT envelope.content,envelope.digest,selection.content,generation.value,anchor_content.content,anchor_content.digest,selector_content.content,selector_content.digest,declaration.content,declaration.digest FROM envelope CROSS JOIN selection CROSS JOIN generation CROSS JOIN anchor_content CROSS JOIN selector_content CROSS JOIN declaration"
def capture_row(db):
    rows=db.execute(QUERY).fetchall()
    return rows[0] if len(rows)==1 else None
def project_single_row(row,g):
    out=dict(status="hold",single_local_row_match=False,global_current_verified=False,**dict.fromkeys([k for k in FLAGS if k!="global_current_verified"],False))
    c=context_for(g)
    if c is None:return out
    if type(row) is not tuple or len(row)!=10 or type(row[3]) is not int or row[3]!=g:return out
    if validate_pair(row[:3],c["recipient_context_digest"])["category"]!="local-pair-capture-match":return out
    expected=tuple(v for raw in (ANCHOR_RAW[g],SELECTOR_RAW[g],DECLARATION_RAW[g]) for v in (raw,digest_text(raw)))
    if row[4:]!=expected:return out
    out.update(status="single-local-row-match",single_local_row_match=True)
    return out
