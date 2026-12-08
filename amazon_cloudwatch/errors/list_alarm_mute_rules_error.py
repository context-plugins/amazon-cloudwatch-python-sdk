from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAlarmMuteRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAlarmMuteRulesError:
    def map(self, status_code: int, content: bytes) -> ListAlarmMuteRulesErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_alarm_mute_rules_error_mapper: Final[ErrorMapper[ListAlarmMuteRulesErrorBody]] = _ListAlarmMuteRulesError()
