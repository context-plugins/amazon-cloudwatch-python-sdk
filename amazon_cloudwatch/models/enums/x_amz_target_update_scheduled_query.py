from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateScheduledQuery(str, Enum):
    LOGS_20140328_UPDATE_SCHEDULED_QUERY = "Logs_20140328.UpdateScheduledQuery"

    __str__ = str.__str__


XAmzTargetUpdateScheduledQueryOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateScheduledQuery | str, open_enum_validator(XAmzTargetUpdateScheduledQuery)
]
