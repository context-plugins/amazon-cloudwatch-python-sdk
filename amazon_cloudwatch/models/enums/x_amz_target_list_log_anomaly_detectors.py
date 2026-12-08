from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListLogAnomalyDetectors(str, Enum):
    LOGS_20140328_LIST_LOG_ANOMALY_DETECTORS = "Logs_20140328.ListLogAnomalyDetectors"

    __str__ = str.__str__


XAmzTargetListLogAnomalyDetectorsOrStr: TypeAlias = Annotated[
    XAmzTargetListLogAnomalyDetectors | str, open_enum_validator(XAmzTargetListLogAnomalyDetectors)
]
