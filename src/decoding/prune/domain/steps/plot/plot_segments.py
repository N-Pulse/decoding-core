# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np
import matplotlib.pyplot as plt

from typing import ClassVar
from dataclasses import dataclass
from pypeline import Step, StepRegistry

from ...actors import Segment


# ================================================================
# 1. Section: Class definition
# ================================================================
@StepRegistry.register("plot_segments")
@dataclass
class PlotSegments(Step[Segment, Segment]):
    mutable: ClassVar[bool] = False
    n_epochs: int = 4
    seed: int = 0

    def run(self, data: Segment) -> Segment | None:
        # 1. Picks random epochs
        rng = np.random.default_rng(self.seed)
        n_epochs = min(self.n_epochs, data.labels.size)
        picks = np.sort(rng.choice(data.labels.size, n_epochs, replace=False))
        time = np.arange(data.signal.shape[2]) / data.sfreq

        # 2. Plots one channel per row and one epoch per column
        _, axes = plt.subplots(
            len(data.channel_names),
            n_epochs,
            sharex=True,
            sharey="col",
            squeeze=False,
            layout="constrained",
        )
        for col, epoch in enumerate(picks):
            axes[0, col].set_title(f"Label {data.labels[epoch]}")
            for row, channel in enumerate(data.channel_names):
                axes[row, col].plot(time, data.signal[epoch, row])
                axes[row, 0].set_ylabel(channel)

        plt.suptitle(data.path_of_origin.name)
        plt.show()

    def validate_input(self, data: Segment) -> None:
        return super().validate_input(data)

    def validate_output(self, output: Segment) -> None:
        return super().validate_output(output)
