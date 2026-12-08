from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeQueriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeQueriesError:
    def map(self, status_code: int, content: bytes) -> DescribeQueriesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_queries_error_mapper: Final[ErrorMapper[DescribeQueriesErrorBody]] = _DescribeQueriesError()
