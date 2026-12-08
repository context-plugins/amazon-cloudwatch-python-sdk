from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartOTelEnrichmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartOTelEnrichmentError:
    def map(self, status_code: int, content: bytes) -> StartOTelEnrichmentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_o_tel_enrichment_error_mapper: Final[ErrorMapper[StartOTelEnrichmentErrorBody]] = _StartOTelEnrichmentError()
