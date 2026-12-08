from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartQuery(str, Enum):
    LOGS_20140328_START_QUERY = "Logs_20140328.StartQuery"

    __str__ = str.__str__


XAmzTargetStartQueryOrStr: TypeAlias = Annotated[XAmzTargetStartQuery | str, open_enum_validator(XAmzTargetStartQuery)]
