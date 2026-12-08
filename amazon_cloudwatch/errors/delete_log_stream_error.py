from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLogStreamErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLogStreamError:
    def map(self, status_code: int, content: bytes) -> DeleteLogStreamErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_log_stream_error_mapper: Final[ErrorMapper[DeleteLogStreamErrorBody]] = _DeleteLogStreamError()
