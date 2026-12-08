from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_resource_not_found_exception import ApplicationSignalsResourceNotFoundException
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException
from ..models.validation_exception import ValidationException

ListServiceLevelObjectiveExclusionWindowsErrorBody: TypeAlias = (
    ValidationException | ApplicationSignalsResourceNotFoundException | ApplicationSignalsThrottlingException | RawError
)


@dataclass(frozen=True, slots=True)
class _ListServiceLevelObjectiveExclusionWindowsError:
    def map(self, status_code: int, content: bytes) -> ListServiceLevelObjectiveExclusionWindowsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 404:
                return decode_json[ApplicationSignalsResourceNotFoundException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


list_service_level_objective_exclusion_windows_error_mapper: Final[
    ErrorMapper[ListServiceLevelObjectiveExclusionWindowsErrorBody]
] = _ListServiceLevelObjectiveExclusionWindowsError()
