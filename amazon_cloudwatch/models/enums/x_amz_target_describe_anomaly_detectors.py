from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAnomalyDetectors(str, Enum):
    GRANITE_SERVICE_VERSION20100801_DESCRIBE_ANOMALY_DETECTORS = "GraniteServiceVersion20100801.DescribeAnomalyDetectors"

    __str__ = str.__str__


XAmzTargetDescribeAnomalyDetectorsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAnomalyDetectors | str, open_enum_validator(XAmzTargetDescribeAnomalyDetectors)
]
