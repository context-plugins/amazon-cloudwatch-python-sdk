from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeQueryDefinitionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeQueryDefinitionsError:
    def map(self, status_code: int, content: bytes) -> DescribeQueryDefinitionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_query_definitions_error_mapper: Final[
    ErrorMapper[DescribeQueryDefinitionsErrorBody]
] = _DescribeQueryDefinitionsError()
