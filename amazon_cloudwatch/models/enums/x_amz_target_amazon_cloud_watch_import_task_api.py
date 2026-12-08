from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchImportTaskApi(str, Enum):
    LOGS_20140328_CANCEL_IMPORT_TASK = "Logs_20140328.CancelImportTask"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchImportTaskApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchImportTaskApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchImportTaskApi)
]
