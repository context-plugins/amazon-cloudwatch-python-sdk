from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeFieldIndexesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeFieldIndexesError:
    def map(self, status_code: int, content: bytes) -> DescribeFieldIndexesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_field_indexes_error_mapper: Final[ErrorMapper[DescribeFieldIndexesErrorBody]] = _DescribeFieldIndexesError()
