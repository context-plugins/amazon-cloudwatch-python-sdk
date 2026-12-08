from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateResourceMetricsConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateResourceMetricsConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateResourceMetricsConfigurationErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_resource_metrics_configuration_error_mapper: Final[
    ErrorMapper[UpdateResourceMetricsConfigurationErrorBody]
] = _UpdateResourceMetricsConfigurationError()
