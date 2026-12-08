from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_access_denied_exception import ApplicationSignalsAccessDeniedException
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException
from ..models.validation_exception import ValidationException

StartDiscoveryErrorBody: TypeAlias = (
    ValidationException | ApplicationSignalsAccessDeniedException | ApplicationSignalsThrottlingException | RawError
)


@dataclass(frozen=True, slots=True)
class _StartDiscoveryError:
    def map(self, status_code: int, content: bytes) -> StartDiscoveryErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 403:
                return decode_json[ApplicationSignalsAccessDeniedException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


start_discovery_error_mapper: Final[ErrorMapper[StartDiscoveryErrorBody]] = _StartDiscoveryError()
