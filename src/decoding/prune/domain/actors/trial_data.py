# ================================================================
# 0. Section: IMPORTS
# ================================================================
from dataclasses import dataclass

from numpy.typing import NDArray

from .file_meta import FileMeta



# ================================================================
# 1. Section: Functions
# ================================================================
@dataclass
class TrialData(FileMeta):
    signal: NDArray  # shape (channels, time)
    markers: NDArray  # shape (, time)
    channel_names: list[str]
    sfreq: float
