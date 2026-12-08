from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLogAnomalyDetectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLogAnomalyDetectorError:
    def map(self, status_code: int, content: bytes) -> DeleteLogAnomalyDetectorErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_log_anomaly_detector_error_mapper: Final[
    ErrorMapper[DeleteLogAnomalyDetectorErrorBody]
] = _DeleteLogAnomalyDetectorError()
