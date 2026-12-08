from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeFieldIndexes(str, Enum):
    LOGS_20140328_DESCRIBE_FIELD_INDEXES = "Logs_20140328.DescribeFieldIndexes"

    __str__ = str.__str__


XAmzTargetDescribeFieldIndexesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeFieldIndexes | str, open_enum_validator(XAmzTargetDescribeFieldIndexes)
]
