from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_value_amazon_cloud_watch_amazon_cloudwatch_api_api import (
    StateValueAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
)


class SetAlarmStateInput(SdkBaseModel):
    alarm_name: str = Field(alias="AlarmName")
    """The name of the alarm."""

    state_value: StateValueAmazonCloudWatchAmazonCloudwatchApiApiOrStr = Field(alias="StateValue")
    """The value of the state."""

    state_reason: str = Field(alias="StateReason")
    """The reason that this alarm is set to this specific state, in text format."""

    state_reason_data: Optional[str] = Field(default=UNSET, alias="StateReasonData")
    """The reason that this alarm is set to this specific state, in JSON format. For SNS or EC2 alarm actions, this is
    just informational. But for EC2 Auto Scaling or application Auto Scaling alarm actions, the Auto Scaling policy uses
    the information in this field to take the correct action."""


class SetAlarmStateInputDict(TypedDict):
    alarm_name: str
    state_value: StateValueAmazonCloudWatchAmazonCloudwatchApiApiOrStr
    state_reason: str
    state_reason_data: NotRequired[str]
