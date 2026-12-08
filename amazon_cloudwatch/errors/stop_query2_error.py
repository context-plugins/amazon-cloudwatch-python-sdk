from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopQuery2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopQuery2Error:
    def map(self, status_code: int, content: bytes) -> StopQuery2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_query2_error_mapper: Final[ErrorMapper[StopQuery2ErrorBody]] = _StopQuery2Error()
