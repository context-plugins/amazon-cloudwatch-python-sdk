from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetMetricStatistics2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetMetricStatistics2Error:
    def map(self, status_code: int, content: bytes) -> GetMetricStatistics2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_metric_statistics2_error_mapper: Final[ErrorMapper[GetMetricStatistics2ErrorBody]] = _GetMetricStatistics2Error()
