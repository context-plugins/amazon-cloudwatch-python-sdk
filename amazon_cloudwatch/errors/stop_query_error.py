from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StopQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StopQueryError:
    def map(self, status_code: int, content: bytes) -> StopQueryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


stop_query_error_mapper: Final[ErrorMapper[StopQueryErrorBody]] = _StopQueryError()
