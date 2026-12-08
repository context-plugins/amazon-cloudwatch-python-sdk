from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

FilterLogEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _FilterLogEventsError:
    def map(self, status_code: int, content: bytes) -> FilterLogEventsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


filter_log_events_error_mapper: Final[ErrorMapper[FilterLogEventsErrorBody]] = _FilterLogEventsError()
