from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchSyslogConfigurationApi(str, Enum):
    LOGS_20140328_DELETE_SYSLOG_CONFIGURATION = "Logs_20140328.DeleteSyslogConfiguration"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchSyslogConfigurationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchSyslogConfigurationApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchSyslogConfigurationApi),
]
