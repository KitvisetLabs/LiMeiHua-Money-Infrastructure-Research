"""Public sequential evidence marker, no simultaneous proof."""
from wallet_gte_full_scope_manifest import project_scope
def project_sequential_scope(observations,manifest,independent_generation):
    out=project_scope(observations,manifest,independent_generation)
    if out["status"]=="local-observations-match":out["status"]="sequential-local-observations-match"
    out["simultaneous_state_verified"]=False
    out["observation_method"]="sequential-local-reads"
    return out
