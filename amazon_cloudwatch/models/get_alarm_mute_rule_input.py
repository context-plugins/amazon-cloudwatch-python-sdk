from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAlarmMuteRuleInput(SdkBaseModel):
    alarm_mute_rule_name: str = Field(alias="AlarmMuteRuleName")
    """The name of the alarm mute rule to retrieve."""


class GetAlarmMuteRuleInputDict(TypedDict):
    alarm_mute_rule_name: str
