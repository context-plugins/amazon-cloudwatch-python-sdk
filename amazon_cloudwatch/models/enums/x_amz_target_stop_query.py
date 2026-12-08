from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopQuery(str, Enum):
    LOGS_20140328_STOP_QUERY = "Logs_20140328.StopQuery"

    __str__ = str.__str__


XAmzTargetStopQueryOrStr: TypeAlias = Annotated[XAmzTargetStopQuery | str, open_enum_validator(XAmzTargetStopQuery)]
