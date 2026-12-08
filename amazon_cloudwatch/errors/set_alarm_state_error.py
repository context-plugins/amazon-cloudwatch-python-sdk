from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SetAlarmStateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SetAlarmStateError:
    def map(self, status_code: int, content: bytes) -> SetAlarmStateErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


set_alarm_state_error_mapper: Final[ErrorMapper[SetAlarmStateErrorBody]] = _SetAlarmStateError()
