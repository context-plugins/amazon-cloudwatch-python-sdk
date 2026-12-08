from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutSyslogConfiguration(str, Enum):
    LOGS_20140328_PUT_SYSLOG_CONFIGURATION = "Logs_20140328.PutSyslogConfiguration"

    __str__ = str.__str__


XAmzTargetPutSyslogConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutSyslogConfiguration | str, open_enum_validator(XAmzTargetPutSyslogConfiguration)
]
