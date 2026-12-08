from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetDeliverySourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetDeliverySourceError:
    def map(self, status_code: int, content: bytes) -> GetDeliverySourceErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_delivery_source_error_mapper: Final[ErrorMapper[GetDeliverySourceErrorBody]] = _GetDeliverySourceError()
