from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLogGroupFieldsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLogGroupFieldsError:
    def map(self, status_code: int, content: bytes) -> GetLogGroupFieldsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_log_group_fields_error_mapper: Final[ErrorMapper[GetLogGroupFieldsErrorBody]] = _GetLogGroupFieldsError()
