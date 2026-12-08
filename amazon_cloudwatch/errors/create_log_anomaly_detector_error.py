from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLogAnomalyDetectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLogAnomalyDetectorError:
    def map(self, status_code: int, content: bytes) -> CreateLogAnomalyDetectorErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_log_anomaly_detector_error_mapper: Final[
    ErrorMapper[CreateLogAnomalyDetectorErrorBody]
] = _CreateLogAnomalyDetectorError()
