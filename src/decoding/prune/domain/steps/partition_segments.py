# ================================================================
# 0. Section: IMPORTS
# ================================================================
from typing import ClassVar

from dataclasses import dataclass
from pypeline import Step, StepRegistry
from pypeline.domain.step import StepScope

from ..actors import Segment, SegmentPartition


# ================================================================
# 1. Section: Functions
# ================================================================
@StepRegistry.register("partition_segments")
@dataclass
class PartitionSegments(Step[list[Segment], SegmentPartition]):
    scope: ClassVar[StepScope] = "global"

    def run(self, data: list[Segment]) -> SegmentPartition:
        return SegmentPartition(segments=data)

    def validate_input(self, data: list[Segment]) -> None:
        return super().validate_input(data)

    def validate_output(self, output: SegmentPartition) -> None:
        return super().validate_output(output)
