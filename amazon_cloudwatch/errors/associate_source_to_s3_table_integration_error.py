from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateSourceToS3TableIntegrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateSourceToS3TableIntegrationError:
    def map(self, status_code: int, content: bytes) -> AssociateSourceToS3TableIntegrationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_source_to_s3_table_integration_error_mapper: Final[
    ErrorMapper[AssociateSourceToS3TableIntegrationErrorBody]
] = _AssociateSourceToS3TableIntegrationError()
