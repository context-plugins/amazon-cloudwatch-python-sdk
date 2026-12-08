from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAlarmMuteRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAlarmMuteRuleError:
    def map(self, status_code: int, content: bytes) -> GetAlarmMuteRuleErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_alarm_mute_rule_error_mapper: Final[ErrorMapper[GetAlarmMuteRuleErrorBody]] = _GetAlarmMuteRuleError()
