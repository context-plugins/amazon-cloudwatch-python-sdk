from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutMetricStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutMetricStreamError:
    def map(self, status_code: int, content: bytes) -> PutMetricStreamErrorBody:
        match status_code:
            case 400 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_metric_stream_error_mapper: Final[ErrorMapper[PutMetricStreamErrorBody]] = _PutMetricStreamError()
