from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartQuery2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartQuery2Error:
    def map(self, status_code: int, content: bytes) -> StartQuery2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_query2_error_mapper: Final[ErrorMapper[StartQuery2ErrorBody]] = _StartQuery2Error()
