from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSyslogConfigurations(str, Enum):
    LOGS_20140328_LIST_SYSLOG_CONFIGURATIONS = "Logs_20140328.ListSyslogConfigurations"

    __str__ = str.__str__


XAmzTargetListSyslogConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetListSyslogConfigurations | str, open_enum_validator(XAmzTargetListSyslogConfigurations)
]
