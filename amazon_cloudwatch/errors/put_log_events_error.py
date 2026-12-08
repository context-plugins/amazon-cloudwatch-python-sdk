from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutLogEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutLogEventsError:
    def map(self, status_code: int, content: bytes) -> PutLogEventsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_log_events_error_mapper: Final[ErrorMapper[PutLogEventsErrorBody]] = _PutLogEventsError()
