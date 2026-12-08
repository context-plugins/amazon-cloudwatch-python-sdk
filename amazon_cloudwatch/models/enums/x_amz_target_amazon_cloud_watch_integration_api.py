from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchIntegrationApi(str, Enum):
    LOGS_20140328_DELETE_INTEGRATION = "Logs_20140328.DeleteIntegration"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchIntegrationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchIntegrationApi | str, open_enum_validator(XAmzTargetAmazonCloudWatchIntegrationApi)
]
