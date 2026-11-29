# ================================================================
# 0. Section: IMPORTS
# ================================================================
from dataclasses import dataclass

from .segment import Segment


# ================================================================
# 1. Section: Functions
# ================================================================
@dataclass
class SegmentPartition:
    segments: list[Segment]
