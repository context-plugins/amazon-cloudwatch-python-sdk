from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonCloudWatchQueryDefinitionApi(str, Enum):
    LOGS_20140328_DELETE_QUERY_DEFINITION = "Logs_20140328.DeleteQueryDefinition"

    __str__ = str.__str__


XAmzTargetAmazonCloudWatchQueryDefinitionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonCloudWatchQueryDefinitionApi | str,
    open_enum_validator(XAmzTargetAmazonCloudWatchQueryDefinitionApi),
]
