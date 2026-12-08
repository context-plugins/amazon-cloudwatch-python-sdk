from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutLogAlarmErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutLogAlarmError:
    def map(self, status_code: int, content: bytes) -> PutLogAlarmErrorBody:
        match status_code:
            case 400 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_log_alarm_error_mapper: Final[ErrorMapper[PutLogAlarmErrorBody]] = _PutLogAlarmError()
