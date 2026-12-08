from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogGroupClass(str, Enum):
    """Use this parameter to specify the log group class for this log group. There are four classes: The Standard log
    class supports all CloudWatch Logs features. The Infrequent Access log class supports a subset of CloudWatch Logs
    features and incurs lower costs. The Essentials log class supports a subset of CloudWatch Logs features and incurs
    lower costs. Use the Delivery log class only for delivering Lambda logs to store in Amazon S3 or Amazon Data
    Firehose. Log events in log groups in the Delivery class are kept in CloudWatch Logs for only one day. This log
    class doesn't offer rich CloudWatch Log"""

    STANDARD = "STANDARD"
    INFREQUENT_ACCESS = "INFREQUENT_ACCESS"
    DELIVERY = "DELIVERY"
    ESSENTIALS = "ESSENTIALS"

    __str__ = str.__str__


LogGroupClassOrStr: TypeAlias = Annotated[LogGroupClass | str, open_enum_validator(LogGroupClass)]
