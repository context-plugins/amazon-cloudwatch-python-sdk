from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.rum_access_denied_exception import RumAccessDeniedException
from ..models.rum_conflict_exception import RumConflictException
from ..models.rum_internal_server_exception import RumInternalServerException
from ..models.rum_resource_not_found_exception import RumResourceNotFoundException
from ..models.rum_validation_exception import RumValidationException
from ..models.throttling_exception import ThrottlingException

BatchDeleteRumMetricDefinitionsErrorBody: TypeAlias = (
    RumValidationException
    | RumAccessDeniedException
    | RumResourceNotFoundException
    | RumConflictException
    | ThrottlingException
    | RumInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchDeleteRumMetricDefinitionsError:
    def map(self, status_code: int, content: bytes) -> BatchDeleteRumMetricDefinitionsErrorBody:
        match status_code:
            case 400:
                return decode_json[RumValidationException](content)
            case 403:
                return decode_json[RumAccessDeniedException](content)
            case 404:
                return decode_json[RumResourceNotFoundException](content)
            case 409:
                return decode_json[RumConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[RumInternalServerException](content)
            case _:
                return RawError(status_code, content)


batch_delete_rum_metric_definitions_error_mapper: Final[
    ErrorMapper[BatchDeleteRumMetricDefinitionsErrorBody]
] = _BatchDeleteRumMetricDefinitionsError()
