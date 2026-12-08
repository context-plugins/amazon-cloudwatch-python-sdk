from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_alarm_mute_rules_input import StatusListAlarmMuteRulesInputOrStr


class ListAlarmMuteRulesInput(SdkBaseModel):
    alarm_name: Optional[str] = Field(default=UNSET, alias="AlarmName")
    """Filter results to show only mute rules that target the specified alarm name."""

    statuses: Optional[list[StatusListAlarmMuteRulesInputOrStr]] = Field(default=UNSET, alias="Statuses")
    """Filter results to show only mute rules with the specified statuses. Valid values are SCHEDULED, ACTIVE, or
    EXPIRED."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of mute rules to return in one call. The default is 50."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous call to indicate where to continue retrieving results."""


class ListAlarmMuteRulesInputDict(TypedDict):
    alarm_name: NotRequired[str]
    statuses: NotRequired[list[StatusListAlarmMuteRulesInputOrStr]]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
