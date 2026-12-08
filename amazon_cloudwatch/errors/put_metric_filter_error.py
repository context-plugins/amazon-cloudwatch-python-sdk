from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutMetricFilterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutMetricFilterError:
    def map(self, status_code: int, content: bytes) -> PutMetricFilterErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_metric_filter_error_mapper: Final[ErrorMapper[PutMetricFilterErrorBody]] = _PutMetricFilterError()
