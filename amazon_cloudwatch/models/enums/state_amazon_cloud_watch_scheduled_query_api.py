from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonCloudWatchScheduledQueryApi(str, Enum):
    """The initial state of the scheduled query. Valid values are ENABLED and DISABLED. Default is ENABLED."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateAmazonCloudWatchScheduledQueryApiOrStr: TypeAlias = Annotated[
    StateAmazonCloudWatchScheduledQueryApi | str, open_enum_validator(StateAmazonCloudWatchScheduledQueryApi)
]
