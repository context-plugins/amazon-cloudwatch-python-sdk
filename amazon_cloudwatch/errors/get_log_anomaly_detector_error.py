from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLogAnomalyDetectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLogAnomalyDetectorError:
    def map(self, status_code: int, content: bytes) -> GetLogAnomalyDetectorErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_log_anomaly_detector_error_mapper: Final[
    ErrorMapper[GetLogAnomalyDetectorErrorBody]
] = _GetLogAnomalyDetectorError()
