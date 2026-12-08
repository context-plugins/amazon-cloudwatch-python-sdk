from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAlarmsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAlarmsError:
    def map(self, status_code: int, content: bytes) -> DescribeAlarmsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_alarms_error_mapper: Final[ErrorMapper[DescribeAlarmsErrorBody]] = _DescribeAlarmsError()
