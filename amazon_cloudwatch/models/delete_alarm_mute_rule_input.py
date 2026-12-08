from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAlarmMuteRuleInput(SdkBaseModel):
    alarm_mute_rule_name: str = Field(alias="AlarmMuteRuleName")
    """The name of the alarm mute rule to delete."""


class DeleteAlarmMuteRuleInputDict(TypedDict):
    alarm_mute_rule_name: str
