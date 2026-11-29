# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np
import matplotlib.pyplot as plt

from typing import ClassVar
from matplotlib.patches import Patch
from pypeline import Step, StepRegistry
from dataclasses import dataclass, field

from ...actors import TrialData


# ================================================================
# 1. Section: Class definition
# ================================================================
@StepRegistry.register("plot_trial")
@dataclass
class PlotTrial(Step[TrialData, TrialData]):
    mutable: ClassVar[bool] = False
    start: float = 0.0
    end: float = 10.0
    skip_labels: list[int] = field(default_factory=list)

    def run(self, data: TrialData) -> TrialData | None:
        # 1. Cuts the window and finds where each marker run starts and ends
        lo = round(self.start * data.sfreq)
        hi = min(round(self.end * data.sfreq), data.signal.shape[1])
        markers = data.markers.ravel()[lo:hi]
        starts = np.r_[0, np.flatnonzero(np.diff(markers)) + 1]
        ends = np.r_[starts[1:], markers.size]
        codes = [code for code in np.unique(markers) if code not in self.skip_labels]
        colors = {code: f"C{i}" for i, code in enumerate(codes)}

        # 2. Plots each channel with the marker runs as bands behind it
        fig, axes = plt.subplots(
            len(data.channel_names), sharex=True, squeeze=False, layout="constrained"
        )
        time = np.arange(lo, hi) / data.sfreq
        for ax, channel, signal in zip(axes[:, 0], data.channel_names, data.signal):
            ax.plot(time, signal[lo:hi], color="black", linewidth=0.5)
            ax.set_ylabel(channel)
            for run_start, run_end in zip(starts, ends):
                if markers[run_start] in colors:
                    ax.axvspan(
                        (lo + run_start) / data.sfreq,
                        (lo + run_end) / data.sfreq,
                        color=colors[markers[run_start]],
                        alpha=0.3,
                    )

        # 3. Adds the legend and labels
        handles = [
            Patch(color=c, alpha=0.3, label=str(code)) for code, c in colors.items()
        ]
        fig.legend(handles=handles, loc="outside right upper")
        axes[-1, 0].set_xlabel("Time (s)")
        fig.suptitle(data.path_of_origin.name)
        plt.show()

    def validate_input(self, data: TrialData) -> None:
        duration = data.signal.shape[1] / data.sfreq
        if not 0 <= self.start < min(self.end, duration):
            raise ValueError(
                f"Window [{self.start}, {self.end}] s is outside the recording (0 to {duration} s)"
            )

    def validate_output(self, output: TrialData) -> None:
        return super().validate_output(output)
