from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TagLogGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TagLogGroupError:
    def map(self, status_code: int, content: bytes) -> TagLogGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


tag_log_group_error_mapper: Final[ErrorMapper[TagLogGroupErrorBody]] = _TagLogGroupError()
