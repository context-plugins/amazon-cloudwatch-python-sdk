from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchLogPatternApi(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_CREATE_LOG_PATTERN = "EC2WindowsBarleyService.CreateLogPattern"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchLogPatternApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchLogPatternApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchLogPatternApi)
]
