from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .mute_targets import MuteTargets, MuteTargetsDict
from .rule import Rule, RuleDict
from .tag_model import TagModel, TagModelDict


class PutAlarmMuteRuleInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the alarm mute rule. This name must be unique within your Amazon Web Services account and region."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the alarm mute rule that helps you identify its purpose."""

    rule: Rule = Field(alias="Rule")
    mute_targets: Optional[MuteTargets] = Field(default=UNSET, alias="MuteTargets")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of key-value pairs to associate with the alarm mute rule. You can use tags to categorize and manage your
    mute rules."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The date and time after which the mute rule takes effect, specified as a timestamp in ISO 8601 format (for
    example, 2026-04-15T08:00:00Z). If not specified, the mute rule takes effect immediately upon creation and the mutes
    are applied as per the schedule expression."""

    expire_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpireDate")
    """The date and time when the mute rule expires and is no longer evaluated, specified as a timestamp in ISO 8601
    format (for example, 2026-12-31T23:59:59Z). After this time, the rule status becomes EXPIRED and will no longer mute
    the targeted alarms."""


class PutAlarmMuteRuleInputDict(TypedDict):
    name: str
    description: NotRequired[str]
    rule: RuleDict
    mute_targets: NotRequired[MuteTargetsDict]
    tags: NotRequired[list[TagModelDict]]
    start_date: NotRequired[RFC3339DateTime]
    expire_date: NotRequired[RFC3339DateTime]
