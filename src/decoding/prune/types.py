# ================================================================
# 0. Section: IMPORTS
# ================================================================
from typing import Literal

# ================================================================
# 1. Section: Types
# ================================================================
SignalType = Literal["emg", "eeg"]
FilterType = Literal["bandpass", "bandstop", "lowpass", "highpass"]
VoltageUnit = Literal["V", "mV", "uV", "nV"]
