from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_mute_rule_summary import AlarmMuteRuleSummary, AlarmMuteRuleSummaryDict


class ListAlarmMuteRulesOutput(SdkBaseModel):
    alarm_mute_rule_summaries: Optional[list[AlarmMuteRuleSummary]] = Field(
        default=UNSET, alias="AlarmMuteRuleSummaries"
    )
    """A list of alarm mute rule summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use when requesting the next set of results. If this field is absent, there are no more results to
    retrieve."""


class ListAlarmMuteRulesOutputDict(TypedDict):
    alarm_mute_rule_summaries: NotRequired[list[AlarmMuteRuleSummaryDict]]
    next_token: NotRequired[str]
