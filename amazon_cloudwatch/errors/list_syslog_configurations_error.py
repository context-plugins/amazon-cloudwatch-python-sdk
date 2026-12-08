from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSyslogConfigurationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSyslogConfigurationsError:
    def map(self, status_code: int, content: bytes) -> ListSyslogConfigurationsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_syslog_configurations_error_mapper: Final[
    ErrorMapper[ListSyslogConfigurationsErrorBody]
] = _ListSyslogConfigurationsError()
