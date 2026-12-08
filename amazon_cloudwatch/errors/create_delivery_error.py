from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDeliveryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDeliveryError:
    def map(self, status_code: int, content: bytes) -> CreateDeliveryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_delivery_error_mapper: Final[ErrorMapper[CreateDeliveryErrorBody]] = _CreateDeliveryError()
