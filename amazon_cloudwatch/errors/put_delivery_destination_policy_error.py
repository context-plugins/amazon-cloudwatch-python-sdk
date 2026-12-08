from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutDeliveryDestinationPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutDeliveryDestinationPolicyError:
    def map(self, status_code: int, content: bytes) -> PutDeliveryDestinationPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_delivery_destination_policy_error_mapper: Final[
    ErrorMapper[PutDeliveryDestinationPolicyErrorBody]
] = _PutDeliveryDestinationPolicyError()
