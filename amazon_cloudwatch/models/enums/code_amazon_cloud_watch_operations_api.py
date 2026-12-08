from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonCloudWatchOperationsApi(str, Enum):
    """Error code indicating the type of failure."""

    RESOURCE_NOT_FOUND_EXCEPTION = "ResourceNotFoundException"
    ACCESS_DENIED_EXCEPTION = "AccessDeniedException"
    INTERNAL_SERVICE_EXCEPTION = "InternalServiceException"

    __str__ = str.__str__


CodeAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    CodeAmazonCloudWatchOperationsApi | str, open_enum_validator(CodeAmazonCloudWatchOperationsApi)
]
