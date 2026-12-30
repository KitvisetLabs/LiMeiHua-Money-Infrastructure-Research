"""Independent synthetic expected digest file, local only."""
from pathlib import Path
from hashlib import sha256
from wallet_gte_complete_expectation import observe_complete
def observe_durable(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch,expected_file,expected_file_pin):
    neutral={"observation":"hold","simultaneous_state":None,"authority":False}
    if type(expected_file_pin) is not str:return neutral
    try:current=Path(expected_file).read_bytes()
    except (TypeError,ValueError,OSError):return neutral
    if len(current)!=64 or sha256(current).hexdigest()!=expected_file_pin:return neutral
    try:expected=current.decode("ascii")
    except UnicodeError:return neutral
    return observe_complete(path,artifact,pin,raw,phase,epoch_artifact,epoch_pin,epoch,expected)
