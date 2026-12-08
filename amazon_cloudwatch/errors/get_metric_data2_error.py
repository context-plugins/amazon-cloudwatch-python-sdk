from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetMetricData2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetMetricData2Error:
    def map(self, status_code: int, content: bytes) -> GetMetricData2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_metric_data2_error_mapper: Final[ErrorMapper[GetMetricData2ErrorBody]] = _GetMetricData2Error()
