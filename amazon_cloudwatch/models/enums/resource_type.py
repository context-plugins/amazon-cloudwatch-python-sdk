from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceType(str, Enum):
    AWS_CLOUD_WATCH_METRIC = "AWS::CloudWatch::Metric"
    AWS_LOGS_LOG_GROUP = "AWS::Logs::LogGroup"
    AWS_X_RAY_TRACE = "AWS::XRay::Trace"
    AWS_APPLICATION_INSIGHTS_APPLICATION = "AWS::ApplicationInsights::Application"
    AWS_INTERNET_MONITOR_MONITOR = "AWS::InternetMonitor::Monitor"
    AWS_APPLICATION_SIGNALS_SERVICE = "AWS::ApplicationSignals::Service"
    AWS_APPLICATION_SIGNALS_SERVICE_LEVEL_OBJECTIVE = "AWS::ApplicationSignals::ServiceLevelObjective"

    __str__ = str.__str__


ResourceTypeOrStr: TypeAlias = Annotated[ResourceType | str, open_enum_validator(ResourceType)]
