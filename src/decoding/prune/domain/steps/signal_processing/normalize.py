# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np

from pypeline import Step, StepRegistry
from dataclasses import dataclass, replace

from ...actors import TrialData


# ================================================================
# 1. Section: Functions
# ================================================================
@StepRegistry.register("normalize")
@dataclass
class Normalize(Step[TrialData, TrialData]):
    codes: list[int] | None = None

    def run(self, data: TrialData) -> TrialData:
        # 1. Picks the samples the mean comes from
        reference = (
            data.signal
            if self.codes is None
            else data.signal[:, np.isin(data.markers, self.codes)]
        )

        # 2. Removes each channel's mean
        norm_signal = data.signal - reference.mean(axis=1, keepdims=True)

        return replace(data, signal=norm_signal)

    def validate_input(self, data: TrialData) -> None:
        if self.codes is not None and not np.isin(data.markers, self.codes).any():
            raise ValueError(
                f"No samples with markers {self.codes} in {data.path_of_origin}"
            )

    def validate_output(self, output: TrialData) -> None:
        return super().validate_output(output)
