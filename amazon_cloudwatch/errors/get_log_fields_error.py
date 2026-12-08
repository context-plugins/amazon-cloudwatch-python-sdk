from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLogFieldsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLogFieldsError:
    def map(self, status_code: int, content: bytes) -> GetLogFieldsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_log_fields_error_mapper: Final[ErrorMapper[GetLogFieldsErrorBody]] = _GetLogFieldsError()
