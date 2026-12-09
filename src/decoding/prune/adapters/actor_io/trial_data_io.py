# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np

from pathlib import Path
from pypeline import ActorIORegistry

from ...domain.actors import TrialData


# ================================================================
# 1. Section: Functions
# ================================================================
def read_npz(path: Path) -> TrialData:
    with np.load(path, allow_pickle=False) as data:
        markers = data["markers"].ravel()
        return TrialData(
            path_of_origin=path,
            signal=data["signal_ch"],
            markers=markers,
            markers_onset = np.flatnonzero(np.r_[True, markers[1:] != markers[:-1]]),
            channel_names=[str(c) for c in data["channel_names"]],
            sfreq=float(data["sfreq"]),
        )


ActorIORegistry.add(
    "TrialData", readers={".npz": read_npz}, writers={}
)
