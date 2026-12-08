from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetScheduledQueryHistoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetScheduledQueryHistoryError:
    def map(self, status_code: int, content: bytes) -> GetScheduledQueryHistoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_scheduled_query_history_error_mapper: Final[
    ErrorMapper[GetScheduledQueryHistoryErrorBody]
] = _GetScheduledQueryHistoryError()
