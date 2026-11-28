# ================================================================
# 0. Section: IMPORTS
# ================================================================
import datetime

from pathlib import Path
from dataclasses import dataclass


# ================================================================
# 1. Section: Class definition
# ================================================================
@dataclass
class FileMeta:
    """
    Path look like:
        YYYY-MM-DD/sub-XX/ses-XX/sourcedata/file.xdf
    """
    path_of_origin: Path

    @property
    def session_id(self) -> int:
        return int(self.path_of_origin.parents[1].name.removeprefix("ses-"))

    @property
    def subject_id(self) -> int:
        return int(self.path_of_origin.parents[2].name.removeprefix("sub-"))

    @property
    def date(self) -> datetime.date:
        return datetime.date.fromisoformat(self.path_of_origin.parents[3].name)
