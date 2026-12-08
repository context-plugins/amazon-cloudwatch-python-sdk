from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeliveryDestinationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeliveryDestinationError:
    def map(self, status_code: int, content: bytes) -> GetDeliveryDestinationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_delivery_destination_error_mapper: Final[
    ErrorMapper[GetDeliveryDestinationErrorBody]
] = _GetDeliveryDestinationError()
