from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDeliveryDestinationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDeliveryDestinationsError:
    def map(self, status_code: int, content: bytes) -> DescribeDeliveryDestinationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_delivery_destinations_error_mapper: Final[
    ErrorMapper[DescribeDeliveryDestinationsErrorBody]
] = _DescribeDeliveryDestinationsError()
