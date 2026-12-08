from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeliveryDestinationPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeliveryDestinationPolicyError:
    def map(self, status_code: int, content: bytes) -> GetDeliveryDestinationPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_delivery_destination_policy_error_mapper: Final[
    ErrorMapper[GetDeliveryDestinationPolicyErrorBody]
] = _GetDeliveryDestinationPolicyError()
