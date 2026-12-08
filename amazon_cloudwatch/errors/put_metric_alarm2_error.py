from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutMetricAlarm2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutMetricAlarm2Error:
    def map(self, status_code: int, content: bytes) -> PutMetricAlarm2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_metric_alarm2_error_mapper: Final[ErrorMapper[PutMetricAlarm2ErrorBody]] = _PutMetricAlarm2Error()
