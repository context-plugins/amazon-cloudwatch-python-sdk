from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_configuration import ActionConfiguration, ActionConfigurationDict
from .enums.actions_suppressed_by import ActionsSuppressedByOrStr
from .enums.state_value import StateValueOrStr


class CompositeAlarm(SdkBaseModel):
    actions_enabled: Optional[bool] = Field(default=UNSET, alias="ActionsEnabled")
    """Indicates whether actions should be executed during any changes to the alarm state."""

    alarm_actions: Optional[list[str]] = Field(default=UNSET, alias="AlarmActions")
    """The actions to execute when this alarm transitions to the ALARM state from any other state. Each action is
    specified as an Amazon Resource Name (ARN)."""

    alarm_arn: Optional[str] = Field(default=UNSET, alias="AlarmArn")
    """The Amazon Resource Name (ARN) of the alarm."""

    alarm_configuration_updated_timestamp: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="AlarmConfigurationUpdatedTimestamp"
    )
    """The time stamp of the last update to the alarm configuration."""

    alarm_description: Optional[str] = Field(default=UNSET, alias="AlarmDescription")
    """The description of the alarm."""

    alarm_name: Optional[str] = Field(default=UNSET, alias="AlarmName")
    """The name of the alarm."""

    alarm_rule: Optional[str] = Field(default=UNSET, alias="AlarmRule")
    """The rule that this alarm uses to evaluate its alarm state."""

    insufficient_data_actions: Optional[list[str]] = Field(default=UNSET, alias="InsufficientDataActions")
    """The actions to execute when this alarm transitions to the INSUFFICIENT_DATA state from any other state. Each
    action is specified as an Amazon Resource Name (ARN)."""

    ok_actions: Optional[list[str]] = Field(default=UNSET, alias="OKActions")
    """The actions to execute when this alarm transitions to the OK state from any other state. Each action is specified
    as an Amazon Resource Name (ARN)."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """An explanation for the alarm state, in text format."""

    state_reason_data: Optional[str] = Field(default=UNSET, alias="StateReasonData")
    """An explanation for the alarm state, in JSON format."""

    state_updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateUpdatedTimestamp")
    """Tracks the timestamp of any state update, even if StateValue doesn't change."""

    state_value: Optional[StateValueOrStr] = Field(default=UNSET, alias="StateValue")
    """The state value for the alarm."""

    state_transitioned_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateTransitionedTimestamp")
    """The timestamp of the last change to the alarm's StateValue."""

    actions_suppressed_by: Optional[ActionsSuppressedByOrStr] = Field(default=UNSET, alias="ActionsSuppressedBy")
    """When the value is ALARM, it means that the actions are suppressed because the suppressor alarm is in ALARM When
    the value is WaitPeriod, it means that the actions are suppressed because the composite alarm is waiting for the
    suppressor alarm to go into into the ALARM state. The maximum waiting time is as specified in
    ActionsSuppressorWaitPeriod. After this time, the composite alarm performs its actions. When the value is
    ExtensionPeriod, it means that the actions are suppressed because the composite alarm is waiting after the
    suppressor alarm went out of the ALARM state. The maximum waiting ti"""

    actions_suppressed_reason: Optional[str] = Field(default=UNSET, alias="ActionsSuppressedReason")
    """Captures the reason for action suppression."""

    actions_suppressor: Optional[str] = Field(default=UNSET, alias="ActionsSuppressor")
    """Actions will be suppressed if the suppressor alarm is in the ALARM state. ActionsSuppressor can be an AlarmName
    or an Amazon Resource Name (ARN) from an existing alarm."""

    actions_suppressor_wait_period: Optional[int] = Field(default=UNSET, alias="ActionsSuppressorWaitPeriod")
    """The maximum time in seconds that the composite alarm waits for the suppressor alarm to go into the ALARM state.
    After this time, the composite alarm performs its actions. WaitPeriod is required only when ActionsSuppressor is
    specified."""

    actions_suppressor_extension_period: Optional[int] = Field(default=UNSET, alias="ActionsSuppressorExtensionPeriod")
    """The maximum time in seconds that the composite alarm waits after suppressor alarm goes out of the ALARM state.
    After this time, the composite alarm performs its actions. ExtensionPeriod is required only when ActionsSuppressor
    is specified."""

    action_configuration: Optional[ActionConfiguration] = Field(default=UNSET, alias="ActionConfiguration")


class CompositeAlarmDict(TypedDict):
    actions_enabled: NotRequired[bool]
    alarm_actions: NotRequired[list[str]]
    alarm_arn: NotRequired[str]
    alarm_configuration_updated_timestamp: NotRequired[RFC3339DateTime]
    alarm_description: NotRequired[str]
    alarm_name: NotRequired[str]
    alarm_rule: NotRequired[str]
    insufficient_data_actions: NotRequired[list[str]]
    ok_actions: NotRequired[list[str]]
    state_reason: NotRequired[str]
    state_reason_data: NotRequired[str]
    state_updated_timestamp: NotRequired[RFC3339DateTime]
    state_value: NotRequired[StateValueOrStr]
    state_transitioned_timestamp: NotRequired[RFC3339DateTime]
    actions_suppressed_by: NotRequired[ActionsSuppressedByOrStr]
    actions_suppressed_reason: NotRequired[str]
    actions_suppressor: NotRequired[str]
    actions_suppressor_wait_period: NotRequired[int]
    actions_suppressor_extension_period: NotRequired[int]
    action_configuration: NotRequired[ActionConfigurationDict]
