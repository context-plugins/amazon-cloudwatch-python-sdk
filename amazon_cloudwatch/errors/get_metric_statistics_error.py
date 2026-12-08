from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetMetricStatisticsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetMetricStatisticsError:
    def map(self, status_code: int, content: bytes) -> GetMetricStatisticsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_metric_statistics_error_mapper: Final[ErrorMapper[GetMetricStatisticsErrorBody]] = _GetMetricStatisticsError()
