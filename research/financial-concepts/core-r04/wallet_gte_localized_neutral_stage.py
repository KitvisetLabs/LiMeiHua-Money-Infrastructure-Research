"""Map strict neutral synthetic public output to existing localization."""
from wallet_gte_localized_availability import FLAGS
from wallet_gte_sequential_localized_scope import localize_sequential,METHOD
def render(marker,locale):
    status="hold"
    if type(marker) is dict and set(marker)=={"observation","simultaneous_state","authority"} and marker["simultaneous_state"] is None and marker["authority"] is False and type(marker["observation"]) is str and marker["observation"]=="sequential-local-match":
        status="sequential-local-observations-match"
    safe=dict(status=status,observation_method=METHOD,simultaneous_state_verified=False,**dict.fromkeys(FLAGS,False))
    return localize_sequential(safe,locale)
