# ================================================================
# 0. Section: IMPORTS
# ================================================================
import h5py

from typing import Any
from pathlib import Path
from pypeline import ActorIORegistry

from ...domain.actors import Segment, SegmentPartition


# ================================================================
# 1. Section: Functions
# ================================================================
def write_h5(actor: SegmentPartition, path: Path) -> None:
    with h5py.File(path, "w") as file:
        for idx, segment in enumerate(actor.segments):
            group = file.create_group(str(idx))
            group["signal"] = segment.signal
            group["labels"] = segment.labels
            group.attrs["path_of_origin"] = str(segment.path_of_origin)
            group.attrs["channel_names"] = segment.channel_names
            group.attrs["sfreq"] = segment.sfreq


def read_h5(path: Path) -> SegmentPartition:
    with h5py.File(path, "r") as file:
        groups: list[Any] = [file[str(idx)] for idx in range(len(file))]
        segments = [
            Segment(
                path_of_origin=Path(str(group.attrs["path_of_origin"])),
                signal=group["signal"][()],
                labels=group["labels"][()],
                channel_names=[str(name) for name in group.attrs["channel_names"]],
                sfreq=float(group.attrs["sfreq"]),
            )
            for group in groups
        ]
    return SegmentPartition(segments=segments)


ActorIORegistry.add(
    "SegmentPartition", readers={".h5": read_h5}, writers={".h5": write_h5}
)
