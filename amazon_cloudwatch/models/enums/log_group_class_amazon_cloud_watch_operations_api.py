from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogGroupClassAmazonCloudWatchOperationsApi(str, Enum):
    """Filters the results by log group class to include only log groups of the specified class."""

    STANDARD = "STANDARD"
    INFREQUENT_ACCESS = "INFREQUENT_ACCESS"
    DELIVERY = "DELIVERY"
    ESSENTIALS = "ESSENTIALS"

    __str__ = str.__str__


LogGroupClassAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    LogGroupClassAmazonCloudWatchOperationsApi | str, open_enum_validator(LogGroupClassAmazonCloudWatchOperationsApi)
]
