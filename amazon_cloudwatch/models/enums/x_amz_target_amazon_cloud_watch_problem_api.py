from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchProblemApi(str, Enum):
    EC2_WINDOWS_BARLEY_SERVICE_DESCRIBE_PROBLEM = "EC2WindowsBarleyService.DescribeProblem"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchProblemApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchProblemApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchProblemApi)
]
