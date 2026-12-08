from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteSyslogConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteSyslogConfigurationError:
    def map(self, status_code: int, content: bytes) -> DeleteSyslogConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_syslog_configuration_error_mapper: Final[
    ErrorMapper[DeleteSyslogConfigurationErrorBody]
] = _DeleteSyslogConfigurationError()
