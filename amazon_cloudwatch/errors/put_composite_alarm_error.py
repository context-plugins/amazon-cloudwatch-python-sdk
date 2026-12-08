from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutCompositeAlarmErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutCompositeAlarmError:
    def map(self, status_code: int, content: bytes) -> PutCompositeAlarmErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_composite_alarm_error_mapper: Final[ErrorMapper[PutCompositeAlarmErrorBody]] = _PutCompositeAlarmError()
