from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLogPatternsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLogPatternsError:
    def map(self, status_code: int, content: bytes) -> ListLogPatternsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_log_patterns_error_mapper: Final[ErrorMapper[ListLogPatternsErrorBody]] = _ListLogPatternsError()
