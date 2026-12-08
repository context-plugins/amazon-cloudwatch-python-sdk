from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetResourceMetricsConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetResourceMetricsConfigurationError:
    def map(self, status_code: int, content: bytes) -> GetResourceMetricsConfigurationErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_resource_metrics_configuration_error_mapper: Final[
    ErrorMapper[GetResourceMetricsConfigurationErrorBody]
] = _GetResourceMetricsConfigurationError()
