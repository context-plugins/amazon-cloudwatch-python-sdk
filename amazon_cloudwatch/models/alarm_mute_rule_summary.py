from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class AlarmMuteRuleSummary(SdkBaseModel):
    alarm_mute_rule_arn: Optional[str] = Field(default=UNSET, alias="AlarmMuteRuleArn")
    """The Amazon Resource Name (ARN) of the alarm mute rule."""

    expire_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpireDate")
    """The date and time when the mute rule expires and is no longer evaluated. This field is only present if an
    expiration date was configured."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the alarm mute rule. Valid values are SCHEDULED, ACTIVE, or EXPIRED."""

    mute_type: Optional[str] = Field(default=UNSET, alias="MuteType")
    """Indicates whether the mute rule is one-time or recurring. Valid values are ONE_TIME or RECURRING."""

    last_updated_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTimestamp")
    """The date and time when the mute rule was last updated."""


class AlarmMuteRuleSummaryDict(TypedDict):
    alarm_mute_rule_arn: NotRequired[str]
    expire_date: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusOrStr]
    mute_type: NotRequired[str]
    last_updated_timestamp: NotRequired[RFC3339DateTime]
