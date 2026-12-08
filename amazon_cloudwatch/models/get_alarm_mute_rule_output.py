from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr
from .mute_targets import MuteTargets, MuteTargetsDict
from .rule import Rule, RuleDict


class GetAlarmMuteRuleOutput(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the alarm mute rule."""

    alarm_mute_rule_arn: Optional[str] = Field(default=UNSET, alias="AlarmMuteRuleArn")
    """The Amazon Resource Name (ARN) of the alarm mute rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the alarm mute rule."""

    rule: Optional[Rule] = Field(default=UNSET, alias="Rule")
    mute_targets: Optional[MuteTargets] = Field(default=UNSET, alias="MuteTargets")
    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The date and time when the mute rule becomes active. If not set, the rule is active immediately."""

    expire_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpireDate")
    """The date and time when the mute rule expires and is no longer evaluated."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the alarm mute rule. Valid values are SCHEDULED, ACTIVE, or EXPIRED."""

    last_updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTimestamp")
    """The date and time when the mute rule was last updated."""

    mute_type: Optional[str] = Field(default=UNSET, alias="MuteType")
    """Indicates whether the mute rule is one-time or recurring. Valid values are ONE_TIME or RECURRING."""


class GetAlarmMuteRuleOutputDict(TypedDict):
    name: NotRequired[str]
    alarm_mute_rule_arn: NotRequired[str]
    description: NotRequired[str]
    rule: NotRequired[RuleDict]
    mute_targets: NotRequired[MuteTargetsDict]
    start_date: NotRequired[RFC3339DateTime]
    expire_date: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusOrStr]
    last_updated_timestamp: NotRequired[RFC3339DateTime]
    mute_type: NotRequired[str]
