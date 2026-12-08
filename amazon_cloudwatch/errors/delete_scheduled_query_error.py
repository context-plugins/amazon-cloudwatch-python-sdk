from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteScheduledQueryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteScheduledQueryError:
    def map(self, status_code: int, content: bytes) -> DeleteScheduledQueryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_scheduled_query_error_mapper: Final[ErrorMapper[DeleteScheduledQueryErrorBody]] = _DeleteScheduledQueryError()
