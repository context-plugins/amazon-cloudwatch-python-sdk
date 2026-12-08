from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateOTelEnrichmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateOTelEnrichmentError:
    def map(self, status_code: int, content: bytes) -> UpdateOTelEnrichmentErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_o_tel_enrichment_error_mapper: Final[ErrorMapper[UpdateOTelEnrichmentErrorBody]] = _UpdateOTelEnrichmentError()
