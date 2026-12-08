from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAnomalyDetectorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnomalyDetectorError:
    def map(self, status_code: int, content: bytes) -> DeleteAnomalyDetectorErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_anomaly_detector_error_mapper: Final[ErrorMapper[DeleteAnomalyDetectorErrorBody]] = _DeleteAnomalyDetectorError()
