from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopMetricStreamsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopMetricStreamsError:
    def map(self, status_code: int, content: bytes) -> StopMetricStreamsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_metric_streams_error_mapper: Final[ErrorMapper[StopMetricStreamsErrorBody]] = _StopMetricStreamsError()
