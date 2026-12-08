from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricSourceTypeSlosRequest(str, Enum):
    SERVICE_OPERATION = "ServiceOperation"
    CLOUD_WATCH_METRIC = "CloudWatchMetric"
    SERVICE_DEPENDENCY = "ServiceDependency"
    APP_MONITOR = "AppMonitor"
    CANARY = "Canary"
    SERVICE = "Service"

    __str__ = str.__str__


MetricSourceTypeSlosRequestOrStr: TypeAlias = Annotated[
    MetricSourceTypeSlosRequest | str, open_enum_validator(MetricSourceTypeSlosRequest)
]
