from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricSourceType(str, Enum):
    """Displays the SLI metric source type for this SLO. Supported types are: Service operation Service dependency
    Service CloudWatch metric AppMonitor Canary"""

    SERVICE_OPERATION = "ServiceOperation"
    CLOUD_WATCH_METRIC = "CloudWatchMetric"
    SERVICE_DEPENDENCY = "ServiceDependency"
    APP_MONITOR = "AppMonitor"
    CANARY = "Canary"
    SERVICE = "Service"

    __str__ = str.__str__


MetricSourceTypeOrStr: TypeAlias = Annotated[MetricSourceType | str, open_enum_validator(MetricSourceType)]
