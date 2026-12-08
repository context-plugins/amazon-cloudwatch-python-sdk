from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLogPatternSetsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLogPatternSetsError:
    def map(self, status_code: int, content: bytes) -> ListLogPatternSetsErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_log_pattern_sets_error_mapper: Final[ErrorMapper[ListLogPatternSetsErrorBody]] = _ListLogPatternSetsError()
