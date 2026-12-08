from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDeliveriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDeliveriesError:
    def map(self, status_code: int, content: bytes) -> DescribeDeliveriesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_deliveries_error_mapper: Final[ErrorMapper[DescribeDeliveriesErrorBody]] = _DescribeDeliveriesError()
