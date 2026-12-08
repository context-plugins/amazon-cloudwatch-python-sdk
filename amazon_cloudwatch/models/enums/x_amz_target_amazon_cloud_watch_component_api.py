from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchComponentApi(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_CREATE_COMPONENT = "EC2WindowsBarleyService.CreateComponent"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchComponentApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchComponentApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchComponentApi)
]
