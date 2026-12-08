from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDeliveryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDeliveryError:
    def map(self, status_code: int, content: bytes) -> DeleteDeliveryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_delivery_error_mapper: Final[ErrorMapper[DeleteDeliveryErrorBody]] = _DeleteDeliveryError()
