from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.application_signals_throttling_exception import ApplicationSignalsThrottlingException
from ..models.validation_exception import ValidationException

ListAuditFindingsErrorBody: TypeAlias = ValidationException | ApplicationSignalsThrottlingException | RawError


@dataclass(frozen=True, slots=True)
class _ListAuditFindingsError:
    def map(self, status_code: int, content: bytes) -> ListAuditFindingsErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 429:
                return decode_json[ApplicationSignalsThrottlingException](content)
            case _:
                return RawError(status_code, content)


list_audit_findings_error_mapper: Final[ErrorMapper[ListAuditFindingsErrorBody]] = _ListAuditFindingsError()
