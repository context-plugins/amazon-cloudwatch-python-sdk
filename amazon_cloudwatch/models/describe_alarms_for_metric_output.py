from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_alarm import MetricAlarm, MetricAlarmDict


class DescribeAlarmsForMetricOutput(SdkBaseModel):
    metric_alarms: Optional[list[MetricAlarm]] = Field(default=UNSET, alias="MetricAlarms")
    """The information for each alarm with the specified metric."""


class DescribeAlarmsForMetricOutputDict(TypedDict):
    metric_alarms: NotRequired[list[MetricAlarmDict]]
