from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutAlarmMuteRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutAlarmMuteRuleError:
    def map(self, status_code: int, content: bytes) -> PutAlarmMuteRuleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_alarm_mute_rule_error_mapper: Final[ErrorMapper[PutAlarmMuteRuleErrorBody]] = _PutAlarmMuteRuleError()
