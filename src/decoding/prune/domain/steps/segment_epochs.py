# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np

from pypeline import Step, StepRegistry
from dataclasses import dataclass, field

from ..actors import TrialData, Segment


# ================================================================
# 1. Section: Functions
# ================================================================
@StepRegistry.register("segment_epochs")
@dataclass
class SegmentEpochs(Step[TrialData, Segment]):
    tmin: float = -0.5
    tmax: float = 5.0
    drop_labels: list[int] = field(default_factory=list)

    def run(self, data: TrialData) -> Segment | None:
        # 1. Builds a window around each marker onset
        onsets = data.markers_onset
        labels = data.markers[onsets]
        lo = onsets + round(self.tmin * data.sfreq)
        hi = onsets + round(self.tmax * data.sfreq)

        # 2. Drops windows past the edges or with unwanted labels
        n_samples = data.signal.shape[1]
        keep = (lo >= 0) & (hi <= n_samples) & ~np.isin(labels, self.drop_labels)
        if not keep.any():
            return None

        # 3. Stacks the windows into epochs
        epochs = np.stack([data.signal[:, a:b] for a, b in zip(lo[keep], hi[keep])])

        breakpoint()
        return Segment(
            path_of_origin=data.path_of_origin,
            signal=epochs,
            labels=labels[keep],
            channel_names=data.channel_names,
            sfreq=data.sfreq,
        )

    def validate_input(self, data: TrialData) -> None:
        return super().validate_input(data)

    def validate_output(self, output: Segment) -> None:
        return super().validate_output(output)
