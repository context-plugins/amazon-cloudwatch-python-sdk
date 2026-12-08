from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLogRecordErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLogRecordError:
    def map(self, status_code: int, content: bytes) -> GetLogRecordErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_log_record_error_mapper: Final[ErrorMapper[GetLogRecordErrorBody]] = _GetLogRecordError()
