from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAnomalyDetectorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAnomalyDetectorsError:
    def map(self, status_code: int, content: bytes) -> DescribeAnomalyDetectorsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_anomaly_detectors_error_mapper: Final[
    ErrorMapper[DescribeAnomalyDetectorsErrorBody]
] = _DescribeAnomalyDetectorsError()
