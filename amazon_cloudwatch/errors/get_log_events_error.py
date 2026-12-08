from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetLogEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetLogEventsError:
    def map(self, status_code: int, content: bytes) -> GetLogEventsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_log_events_error_mapper: Final[ErrorMapper[GetLogEventsErrorBody]] = _GetLogEventsError()
