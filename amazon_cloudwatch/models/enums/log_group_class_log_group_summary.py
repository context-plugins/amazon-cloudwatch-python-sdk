from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogGroupClassLogGroupSummary(str, Enum):
    """The log group class for this log group. For details about the features supported by each log group class, see Log
    classes"""

    STANDARD = "STANDARD"
    INFREQUENT_ACCESS = "INFREQUENT_ACCESS"
    DELIVERY = "DELIVERY"
    ESSENTIALS = "ESSENTIALS"

    __str__ = str.__str__


LogGroupClassLogGroupSummaryOrStr: TypeAlias = Annotated[
    LogGroupClassLogGroupSummary | str, open_enum_validator(LogGroupClassLogGroupSummary)
]
