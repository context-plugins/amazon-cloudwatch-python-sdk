from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateResourceMetricsConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateResourceMetricsConfigurationError:
    def map(self, status_code: int, content: bytes) -> CreateResourceMetricsConfigurationErrorBody:
        match status_code:
            case 404 | 409:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_resource_metrics_configuration_error_mapper: Final[
    ErrorMapper[CreateResourceMetricsConfigurationErrorBody]
] = _CreateResourceMetricsConfigurationError()
