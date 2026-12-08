from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutSyslogConfigurationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutSyslogConfigurationError:
    def map(self, status_code: int, content: bytes) -> PutSyslogConfigurationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_syslog_configuration_error_mapper: Final[
    ErrorMapper[PutSyslogConfigurationErrorBody]
] = _PutSyslogConfigurationError()
