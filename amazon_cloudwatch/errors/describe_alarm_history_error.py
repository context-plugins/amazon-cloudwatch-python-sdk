from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAlarmHistoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAlarmHistoryError:
    def map(self, status_code: int, content: bytes) -> DescribeAlarmHistoryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_alarm_history_error_mapper: Final[ErrorMapper[DescribeAlarmHistoryErrorBody]] = _DescribeAlarmHistoryError()
