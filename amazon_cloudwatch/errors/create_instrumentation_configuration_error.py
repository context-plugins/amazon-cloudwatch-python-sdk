from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_conflict_exception import ApplicationSignalsConflictException
from ..models.application_signals_service_quota_exceeded_exception import (
    ApplicationSignalsServiceQuotaExceededException,
)
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException
from ..models.validation_exception import ValidationException

CreateInstrumentationConfigurationErrorBody: TypeAlias = (
    ValidationException
    | ApplicationSignalsServiceQuotaExceededException
    | ApplicationSignalsConflictException
    | ApplicationSignalsThrottlingException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateInstrumentationConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateInstrumentationConfigurationErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ApplicationSignalsServiceQuotaExceededException](content)
            case 409:
                return decode_json[ApplicationSignalsConflictException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


create_instrumentation_configuration_error_mapper: Final[
    ErrorMapper[CreateInstrumentationConfigurationErrorBody]
] = _CreateInstrumentationConfigurationError()
