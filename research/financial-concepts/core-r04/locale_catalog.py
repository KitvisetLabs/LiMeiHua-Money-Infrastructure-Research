"""Offline supported locale aliases; neither language registry nor translation validation."""
def resolve_locale(raw):
    """Small offline catalog with explicit known locale aliases; no universal language claim."""
    aliases={"th":"th","th-th":"th","en":"en","en-us":"en","en-gb":"en"}
    if not isinstance(raw,str):return "en",True
    locale=aliases.get(raw.lower())
    return (locale,False) if locale else ("en",True)

