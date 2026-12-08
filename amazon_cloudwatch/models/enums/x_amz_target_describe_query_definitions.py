from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeQueryDefinitions(str, Enum):
    LOGS_20140328_DESCRIBE_QUERY_DEFINITIONS = "Logs_20140328.DescribeQueryDefinitions"

    __str__ = str.__str__


XAmzTargetDescribeQueryDefinitionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeQueryDefinitions | str, open_enum_validator(XAmzTargetDescribeQueryDefinitions)
]
