from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException
from ..models.validation_exception import ValidationException

ListEntityEventsErrorBody: TypeAlias = ValidationException | ApplicationSignalsThrottlingException | RawError


@dataclass(frozen=True, slots=True)
class _ListEntityEventsError:
    def map(self, status_code: int, content: bytes) -> ListEntityEventsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


list_entity_events_error_mapper: Final[ErrorMapper[ListEntityEventsErrorBody]] = _ListEntityEventsError()
