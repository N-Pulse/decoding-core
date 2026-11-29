# ================================================================
# 0. Section: IMPORTS
# ================================================================
import numpy as np

from numpy.typing import NDArray
from dataclasses import dataclass
from pypeline import Step, StepRegistry

from ..actors import XdfData, TrialData


# ================================================================
# 1. Section: Functions
# ================================================================
@StepRegistry.register("uniform_format")
@dataclass
class UniformFormat(Step[XdfData, TrialData]):
    no_marker_value: int = 0

    def run(self, data: XdfData) -> TrialData:
        # 1. Unwraps the data
        marker_stream, signal_stream = data.streams

        # 2. Builds the signal information
        signal = np.asarray(signal_stream["time_series"]).T
        channels = signal_stream["info"]["desc"][0]["channels"][0]["channel"]
        channel_names = [chan["label"][0] for chan in channels]
        sfreq = signal_stream["info"]["nominal_srate"][0]

        # 2. Builds the marker information
        markers, markers_onset = build_markers(
            marker_stream, signal_stream, self.no_marker_value
        )

        return TrialData(
            path_of_origin=data.path_of_origin,
            signal=signal,
            markers=markers,
            markers_onset=markers_onset,
            channel_names=channel_names,
            sfreq=float(sfreq),
        )

    def validate_input(self, data: XdfData) -> None:
        return super().validate_input(data)

    def validate_output(self, output: TrialData) -> None:
        return super().validate_output(output)


# ──────────────────────────────────────────────────────
# 1.1 Subsection: Helper Functions
# ──────────────────────────────────────────────────────
def build_markers(
    marker_stream: dict, signal_stream: dict, bkg_value: int
) -> tuple[NDArray, NDArray]:
    # 1. Builds the time series
    signal_stamps = signal_stream["time_stamps"]
    marker_series = np.full(signal_stamps.size, bkg_value, dtype=int)

    # 2. Get the current information
    marker_old_stamps = marker_stream["time_stamps"]
    marker_old_values = np.asarray(marker_stream["time_series"]).ravel()

    # 3. Build the information back
    onsets = np.array(
        [np.argmin(np.abs(signal_stamps - stamp)) for stamp in marker_old_stamps],
        dtype=int,
    )
    marker_series[onsets] = marker_old_values

    # 4. Unfolds the array filling it
    last_marker = np.where(marker_series != bkg_value, np.arange(marker_series.size), 0)
    np.maximum.accumulate(last_marker, out=last_marker)
    return marker_series[last_marker], onsets
