from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDeliveryDestinationPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDeliveryDestinationPolicyError:
    def map(self, status_code: int, content: bytes) -> DeleteDeliveryDestinationPolicyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_delivery_destination_policy_error_mapper: Final[
    ErrorMapper[DeleteDeliveryDestinationPolicyErrorBody]
] = _DeleteDeliveryDestinationPolicyError()
