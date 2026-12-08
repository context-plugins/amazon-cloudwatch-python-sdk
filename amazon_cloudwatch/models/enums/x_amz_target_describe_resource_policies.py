from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeResourcePolicies(str, Enum):
    LOGS_20140328_DESCRIBE_RESOURCE_POLICIES = "Logs_20140328.DescribeResourcePolicies"

    __str__ = str.__str__


XAmzTargetDescribeResourcePoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeResourcePolicies | str, open_enum_validator(XAmzTargetDescribeResourcePolicies)
]
