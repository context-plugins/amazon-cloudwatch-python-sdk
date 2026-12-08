from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCloudWatchIntegrationApi(str, Enum):
    """The current status of this resource."""

    ACTIVE = "ACTIVE"
    NOT_FOUND = "NOT_FOUND"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusAmazonCloudWatchIntegrationApiOrStr: TypeAlias = Annotated[
    StatusAmazonCloudWatchIntegrationApi | str, open_enum_validator(StatusAmazonCloudWatchIntegrationApi)
]
