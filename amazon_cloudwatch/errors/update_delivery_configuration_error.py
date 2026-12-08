from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDeliveryConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDeliveryConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateDeliveryConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_delivery_configuration_error_mapper: Final[
    ErrorMapper[UpdateDeliveryConfigurationErrorBody]
] = _UpdateDeliveryConfigurationError()
