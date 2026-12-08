from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAnomalyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAnomalyError:
    def map(self, status_code: int, content: bytes) -> UpdateAnomalyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_anomaly_error_mapper: Final[ErrorMapper[UpdateAnomalyErrorBody]] = _UpdateAnomalyError()
