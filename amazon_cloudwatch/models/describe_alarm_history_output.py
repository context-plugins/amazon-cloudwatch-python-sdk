from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .alarm_history_item import AlarmHistoryItem, AlarmHistoryItemDict


class DescribeAlarmHistoryOutput(SdkBaseModel):
    alarm_history_items: Optional[list[AlarmHistoryItem]] = Field(default=UNSET, alias="AlarmHistoryItems")
    """The alarm histories, in JSON format."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that marks the start of the next batch of returned results."""


class DescribeAlarmHistoryOutputDict(TypedDict):
    alarm_history_items: NotRequired[list[AlarmHistoryItemDict]]
    next_token: NotRequired[str]
