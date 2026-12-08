from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeIndexPolicies(str, Enum):
    LOGS_20140328_DESCRIBE_INDEX_POLICIES = "Logs_20140328.DescribeIndexPolicies"

    __str__ = str.__str__


XAmzTargetDescribeIndexPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeIndexPolicies | str, open_enum_validator(XAmzTargetDescribeIndexPolicies)
]
