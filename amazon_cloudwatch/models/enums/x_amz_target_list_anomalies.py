from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAnomalies(str, Enum):
    LOGS_20140328_LIST_ANOMALIES = "Logs_20140328.ListAnomalies"

    __str__ = str.__str__


XAmzTargetListAnomaliesOrStr: TypeAlias = Annotated[
    XAmzTargetListAnomalies | str, open_enum_validator(XAmzTargetListAnomalies)
]
