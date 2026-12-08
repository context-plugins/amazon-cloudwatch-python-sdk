from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLogPatternErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLogPatternError:
    def map(self, status_code: int, content: bytes) -> CreateLogPatternErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_log_pattern_error_mapper: Final[ErrorMapper[CreateLogPatternErrorBody]] = _CreateLogPatternError()
