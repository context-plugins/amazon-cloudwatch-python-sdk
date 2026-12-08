from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAnomaliesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAnomaliesError:
    def map(self, status_code: int, content: bytes) -> ListAnomaliesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_anomalies_error_mapper: Final[ErrorMapper[ListAnomaliesErrorBody]] = _ListAnomaliesError()
