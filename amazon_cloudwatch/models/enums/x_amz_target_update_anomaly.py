from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateAnomaly(str, Enum):
    LOGS_20140328_UPDATE_ANOMALY = "Logs_20140328.UpdateAnomaly"

    __str__ = str.__str__


XAmzTargetUpdateAnomalyOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateAnomaly | str, open_enum_validator(XAmzTargetUpdateAnomaly)
]
