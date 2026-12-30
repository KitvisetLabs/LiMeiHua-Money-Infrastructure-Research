"""Synthetic scope mapping, not an external clock."""
from wallet_gte_persisted_epoch import read_epoch
PHASE_BY_EPOCH={1:"initial",2:"later"}
def observe_linkage(path,artifact,pin,raw,phase,epoch_artifact,expected,epoch):
    if type(epoch) is not int or epoch not in PHASE_BY_EPOCH or type(phase) is not str or phase!=PHASE_BY_EPOCH[epoch]:
        return {"observation":"hold","simultaneous_state":None,"authority":False}
    return read_epoch(path,artifact,pin,raw,phase,epoch_artifact,expected,epoch)
