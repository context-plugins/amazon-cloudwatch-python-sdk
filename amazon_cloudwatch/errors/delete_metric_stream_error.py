from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteMetricStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteMetricStreamError:
    def map(self, status_code: int, content: bytes) -> DeleteMetricStreamErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_metric_stream_error_mapper: Final[ErrorMapper[DeleteMetricStreamErrorBody]] = _DeleteMetricStreamError()
