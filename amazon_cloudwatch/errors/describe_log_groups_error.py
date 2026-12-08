from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLogGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLogGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeLogGroupsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_log_groups_error_mapper: Final[ErrorMapper[DescribeLogGroupsErrorBody]] = _DescribeLogGroupsError()
