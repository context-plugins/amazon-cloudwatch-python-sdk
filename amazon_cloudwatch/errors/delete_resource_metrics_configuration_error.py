from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteResourceMetricsConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteResourceMetricsConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteResourceMetricsConfigurationErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_resource_metrics_configuration_error_mapper: Final[
    ErrorMapper[DeleteResourceMetricsConfigurationErrorBody]
] = _DeleteResourceMetricsConfigurationError()
