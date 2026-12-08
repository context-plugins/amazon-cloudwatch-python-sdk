from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchApplicationApi(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_CREATE_APPLICATION = "EC2WindowsBarleyService.CreateApplication"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchApplicationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchApplicationApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchApplicationApi)
]
