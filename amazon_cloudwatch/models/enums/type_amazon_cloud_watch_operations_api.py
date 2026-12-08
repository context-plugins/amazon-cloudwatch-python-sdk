from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonCloudWatchOperationsApi(str, Enum):
    EXPLICIT = "EXPLICIT"
    PREFIX = "PREFIX"
    REGEX = "REGEX"

    __str__ = str.__str__


TypeAmazonCloudWatchOperationsApiOrStr: TypeAlias = Annotated[
    TypeAmazonCloudWatchOperationsApi | str, open_enum_validator(TypeAmazonCloudWatchOperationsApi)
]
