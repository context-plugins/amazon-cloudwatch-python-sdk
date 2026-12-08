from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeSubscriptionFiltersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeSubscriptionFiltersError:
    def map(self, status_code: int, content: bytes) -> DescribeSubscriptionFiltersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_subscription_filters_error_mapper: Final[
    ErrorMapper[DescribeSubscriptionFiltersErrorBody]
] = _DescribeSubscriptionFiltersError()
