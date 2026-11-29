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
class Segment(FileMeta):
    signal: NDArray  # shape (epochs, channels, time)
    labels: NDArray  # shape (epochs,)
    channel_names: list[str]
    sfreq: float
