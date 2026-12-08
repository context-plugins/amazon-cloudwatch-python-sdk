from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAnomalyDetector(str, Enum):
    GRANITE_SERVICE_VERSION20100801_PUT_ANOMALY_DETECTOR = "GraniteServiceVersion20100801.PutAnomalyDetector"

    __str__ = str.__str__


XAmzTargetPutAnomalyDetectorOrStr: TypeAlias = Annotated[
    XAmzTargetPutAnomalyDetector | str, open_enum_validator(XAmzTargetPutAnomalyDetector)
]
