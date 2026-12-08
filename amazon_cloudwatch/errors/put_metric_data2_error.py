from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutMetricData2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutMetricData2Error:
    def map(self, status_code: int, content: bytes) -> PutMetricData2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_metric_data2_error_mapper: Final[ErrorMapper[PutMetricData2ErrorBody]] = _PutMetricData2Error()
