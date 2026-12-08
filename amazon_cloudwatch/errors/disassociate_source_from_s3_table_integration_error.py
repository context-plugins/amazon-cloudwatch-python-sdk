from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateSourceFromS3TableIntegrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateSourceFromS3TableIntegrationError:
    def map(self, status_code: int, content: bytes) -> DisassociateSourceFromS3TableIntegrationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_source_from_s3_table_integration_error_mapper: Final[
    ErrorMapper[DisassociateSourceFromS3TableIntegrationErrorBody]
] = _DisassociateSourceFromS3TableIntegrationError()
