from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogGroupClassDescribeLogGroupsRequest(str, Enum):
    """Use this parameter to limit the results to only those log groups in the specified log group class. If you omit
    this parameter, log groups of all classes can be returned. If you specify either INFREQUENT_ACCESS or ESSENTIALS,
    the results include log groups in both the Infrequent Access and Essentials log classes. Specifies the log group
    class for this log group. There are four classes: The Standard log class supports all CloudWatch Logs features. The
    Infrequent Access log class supports a subset of CloudWatch Logs features and incurs lower costs. The Essentials log
    class supports a subset of Cl"""

    STANDARD = "STANDARD"
    INFREQUENT_ACCESS = "INFREQUENT_ACCESS"
    DELIVERY = "DELIVERY"
    ESSENTIALS = "ESSENTIALS"

    __str__ = str.__str__


LogGroupClassDescribeLogGroupsRequestOrStr: TypeAlias = Annotated[
    LogGroupClassDescribeLogGroupsRequest | str, open_enum_validator(LogGroupClassDescribeLogGroupsRequest)
]
