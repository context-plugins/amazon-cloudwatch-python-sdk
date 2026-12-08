from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLogGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLogGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteLogGroupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_log_group_error_mapper: Final[ErrorMapper[DeleteLogGroupErrorBody]] = _DeleteLogGroupError()
