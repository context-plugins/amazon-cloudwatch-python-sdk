from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateComponentConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateComponentConfigurationError:
    def map(self, status_code: int, content: bytes) -> UpdateComponentConfigurationErrorBody:
        match status_code:
            case 400 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_component_configuration_error_mapper: Final[
    ErrorMapper[UpdateComponentConfigurationErrorBody]
] = _UpdateComponentConfigurationError()
