# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np

from pypeline import Step, StepRegistry
from dataclasses import dataclass, replace

from decoding.prune.types import VoltageUnit

from ...actors import TrialData

TO_MICROVOLTS: dict = {"V": 1e6, "mV": 1e3, "uV": 1.0, "nV": 1e-3}


# ================================================================
# 1. Section: Functions
# ================================================================
@StepRegistry.register("quantize")
@dataclass
class Quantize(Step[TrialData, TrialData]):
    step: float
    bits: int = 16
    units: VoltageUnit = "uV"

    def run(self, data: TrialData) -> TrialData:
        # 1. Rounds the signal, in uV, to the nearest ADC level
        step = self.step * TO_MICROVOLTS[self.units]
        levels = np.round(data.signal / step)

        # 2. Saturates at the ADC's signed range
        levels = np.clip(levels, -(2 ** (self.bits - 1)), 2 ** (self.bits - 1) - 1)

        return replace(data, signal=levels * step)

    def validate_input(self, data: TrialData) -> None:
        if self.step <= 0 or self.bits <= 0:
            raise ValueError(
                f"Step ({self.step}) and bits ({self.bits}) must be positive"
            )

    def validate_output(self, output: TrialData) -> None:
        return super().validate_output(output)
