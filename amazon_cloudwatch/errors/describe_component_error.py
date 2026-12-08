from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeComponentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeComponentError:
    def map(self, status_code: int, content: bytes) -> DescribeComponentErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_component_error_mapper: Final[ErrorMapper[DescribeComponentErrorBody]] = _DescribeComponentError()
