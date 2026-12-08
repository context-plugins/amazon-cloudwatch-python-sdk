from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartMetricStreamsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartMetricStreamsError:
    def map(self, status_code: int, content: bytes) -> StartMetricStreamsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_metric_streams_error_mapper: Final[ErrorMapper[StartMetricStreamsErrorBody]] = _StartMetricStreamsError()
