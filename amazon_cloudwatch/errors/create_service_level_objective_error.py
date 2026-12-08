from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_access_denied_exception import ApplicationSignalsAccessDeniedException
from ..models.application_signals_conflict_exception import ApplicationSignalsConflictException
from ..models.application_signals_service_quota_exceeded_exception import (
    ApplicationSignalsServiceQuotaExceededException,
)
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException
from ..models.validation_exception import ValidationException

CreateServiceLevelObjectiveErrorBody: TypeAlias = (
    ValidationException
    | ApplicationSignalsServiceQuotaExceededException
    | ApplicationSignalsAccessDeniedException
    | ApplicationSignalsConflictException
    | ApplicationSignalsThrottlingException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateServiceLevelObjectiveError:
    def map(self, status_code: int, content: bytes) -> CreateServiceLevelObjectiveErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 402:
                return decode_json[ApplicationSignalsServiceQuotaExceededException](content)
            case 403:
                return decode_json[ApplicationSignalsAccessDeniedException](content)
            case 409:
                return decode_json[ApplicationSignalsConflictException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


create_service_level_objective_error_mapper: Final[
    ErrorMapper[CreateServiceLevelObjectiveErrorBody]
] = _CreateServiceLevelObjectiveError()
