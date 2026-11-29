# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np

from typing import Any
from pypeline import Step, StepRegistry
from dataclasses import dataclass, replace

from ..actors import TrialData


# ================================================================
# 1. Section: Class definition
# ================================================================
@StepRegistry.register("marker_unification")
@dataclass
class MarkerUnification(Step[TrialData, TrialData]):
    phase_codes: dict[int, str]
    movement_codes: dict[int, str]
    special_codes: dict[int, str]
    mapping: dict[str, dict[str, Any]]
    no_marker_value: int = 0

    def run(self, data: TrialData) -> TrialData:
        # 1. Collapses each distinct code once, leaving the background untouched
        codes, inverse = np.unique(data.markers, return_inverse=True)
        unified = codes.copy()
        for i, raw in enumerate(codes.tolist()):
            if raw == self.no_marker_value:
                continue
            classes = [
                target["code"]
                for target in self.mapping.values()
                if matches(raw, target, self.special_codes, self.phase_codes)
            ]
            if len(classes) != 1:
                raise ValueError(
                    f"Marker {raw} matches {len(classes)} classes, expected 1 "
                    f"({data.path_of_origin})"
                )
            unified[i] = classes[0]

        # 2. Spreads the collapsed codes back over every sample
        new_markers = unified[inverse].reshape(data.markers.shape)
        return replace(data, markers=new_markers)

    def validate_input(self, data: TrialData) -> None:
        return super().validate_input(data)

    def validate_output(self, output: TrialData) -> None:
        return super().validate_output(output)


# ──────────────────────────────────────────────────────
# 1.1 Subsection: Helper Functions
# ──────────────────────────────────────────────────────
def matches(raw: int, target: dict, special_codes: dict, phase_codes: dict) -> bool:
    if raw in special_codes:
        return raw in target["special_codes"]

    phase, movement = raw // 10000, raw % 100
    if phase not in target["phase_targets"]:
        return False
    match phase_codes.get(phase):
        case "move":
            return movement in target["movement_targets"]
        case "return":
            return movement in target["return_mapping"]
        case _:
            return True
