# ================================================================
# 0. Section: IMPORTS
# ================================================================
from pypeline import Step, StepRegistry
from dataclasses import dataclass, replace
from scipy.signal import butter, sosfilt, sosfiltfilt

from decoding.prune.types import FilterType

from ...actors import TrialData


# ================================================================
# 1. Section: Functions
# ================================================================
@StepRegistry.register("analogue_filter")
@dataclass
class AnalogueFilter(Step[TrialData, TrialData]):
    btype: FilterType
    cutoff: float | list[float]
    order: int = 1

    def run(self, data: TrialData) -> TrialData:
        sos = butter(
            self.order,
            self.cutoff,
            btype=self.btype,
            fs=data.sfreq,
            output="sos",
        )

        filtered = sosfilt(sos, data.signal, axis=1)
        return replace(data, signal=filtered)

    def validate_input(self, data: TrialData) -> None:
        cutoffs = self.cutoff if isinstance(self.cutoff, list) else [self.cutoff]
        expected = 2 if self.btype in ("bandpass", "bandstop") else 1
        if len(cutoffs) != expected:
            raise ValueError(f"{self.btype} needs {expected} cutoff value(s), got {cutoffs}")
        nyquist = data.sfreq / 2
        if not all(0 < f < nyquist for f in cutoffs):
            raise ValueError(f"Cutoffs {cutoffs} must be between 0 and Nyquist ({nyquist} Hz)")

    def validate_output(self, output: TrialData) -> None:
        return super().validate_output(output)
