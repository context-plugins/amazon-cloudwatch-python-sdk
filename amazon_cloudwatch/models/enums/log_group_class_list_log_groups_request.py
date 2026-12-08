from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogGroupClassListLogGroupsRequest(str, Enum):
    """Use this parameter to limit the results to only those log groups in the specified log group class. If you omit
    this parameter, log groups of all classes can be returned."""

    STANDARD = "STANDARD"
    INFREQUENT_ACCESS = "INFREQUENT_ACCESS"
    DELIVERY = "DELIVERY"
    ESSENTIALS = "ESSENTIALS"

    __str__ = str.__str__


LogGroupClassListLogGroupsRequestOrStr: TypeAlias = Annotated[
    LogGroupClassListLogGroupsRequest | str, open_enum_validator(LogGroupClassListLogGroupsRequest)
]
