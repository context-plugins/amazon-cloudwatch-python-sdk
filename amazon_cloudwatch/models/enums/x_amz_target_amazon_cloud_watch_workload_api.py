from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchWorkloadApi(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_ADD_WORKLOAD = "EC2WindowsBarleyService.AddWorkload"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchWorkloadApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchWorkloadApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchWorkloadApi)
]
