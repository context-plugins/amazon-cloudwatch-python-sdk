from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchExportTaskApi(str, Enum):
    LOGS_20140328_CANCEL_EXPORT_TASK = "Logs_20140328.CancelExportTask"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchExportTaskApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchExportTaskApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchExportTaskApi)
]
