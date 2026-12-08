from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSourcesForS3TableIntegrationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSourcesForS3TableIntegrationError:
    def map(self, status_code: int, content: bytes) -> ListSourcesForS3TableIntegrationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_sources_for_s3_table_integration_error_mapper: Final[
    ErrorMapper[ListSourcesForS3TableIntegrationErrorBody]
] = _ListSourcesForS3TableIntegrationError()
