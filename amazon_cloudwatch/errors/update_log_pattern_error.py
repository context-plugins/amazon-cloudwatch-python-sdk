from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateLogPatternErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateLogPatternError:
    def map(self, status_code: int, content: bytes) -> UpdateLogPatternErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_log_pattern_error_mapper: Final[ErrorMapper[UpdateLogPatternErrorBody]] = _UpdateLogPatternError()
