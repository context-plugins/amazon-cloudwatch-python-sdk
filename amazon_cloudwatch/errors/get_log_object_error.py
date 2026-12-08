from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLogObjectErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLogObjectError:
    def map(self, status_code: int, content: bytes) -> GetLogObjectErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_log_object_error_mapper: Final[ErrorMapper[GetLogObjectErrorBody]] = _GetLogObjectError()
