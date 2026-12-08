from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .composite_alarm import CompositeAlarm, CompositeAlarmDict
from .log_alarm import LogAlarm, LogAlarmDict
from .metric_alarm import MetricAlarm, MetricAlarmDict


class DescribeAlarmsOutput(SdkBaseModel):
    composite_alarms: Optional[list[CompositeAlarm]] = Field(default=UNSET, alias="CompositeAlarms")
    """The information about any composite alarms returned by the operation."""

    metric_alarms: Optional[list[MetricAlarm]] = Field(default=UNSET, alias="MetricAlarms")
    """The information about any metric alarms returned by the operation."""

    log_alarms: Optional[list[LogAlarm]] = Field(default=UNSET, alias="LogAlarms")
    """The information about any log alarms returned by the operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that marks the start of the next batch of returned results."""


class DescribeAlarmsOutputDict(TypedDict):
    composite_alarms: NotRequired[list[CompositeAlarmDict]]
    metric_alarms: NotRequired[list[MetricAlarmDict]]
    log_alarms: NotRequired[list[LogAlarmDict]]
    next_token: NotRequired[str]
