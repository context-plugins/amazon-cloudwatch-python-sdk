from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAlarmContributorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAlarmContributorsError:
    def map(self, status_code: int, content: bytes) -> DescribeAlarmContributorsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_alarm_contributors_error_mapper: Final[
    ErrorMapper[DescribeAlarmContributorsErrorBody]
] = _DescribeAlarmContributorsError()
