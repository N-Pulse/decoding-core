# ================================================================
# 0. Section: IMPORTS
# ================================================================
from typing import Any
from dataclasses import dataclass
from collections.abc import Mapping, Sequence

from .file_meta import FileMeta


# ================================================================
# 1. Section: Class definition
# ================================================================
@dataclass
class XdfData(FileMeta):
    streams: Sequence[dict]
    metadata: Mapping[str, Any]
