from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAlarmsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAlarmsError:
    def map(self, status_code: int, content: bytes) -> DeleteAlarmsErrorBody:
        match status_code:
            case 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_alarms_error_mapper: Final[ErrorMapper[DeleteAlarmsErrorBody]] = _DeleteAlarmsError()
