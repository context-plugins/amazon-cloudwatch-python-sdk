from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAccountPolicies(str, Enum):
    LOGS_20140328_DESCRIBE_ACCOUNT_POLICIES = "Logs_20140328.DescribeAccountPolicies"

    __str__ = str.__str__


XAmzTargetDescribeAccountPoliciesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAccountPolicies | str, open_enum_validator(XAmzTargetDescribeAccountPolicies)
]
