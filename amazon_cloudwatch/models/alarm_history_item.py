from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.alarm_type_amazon_cloud_watch_amazon_cloudwatch_api_api import (
    AlarmTypeAmazonCloudWatchAmazonCloudwatchApiApiOrStr,
)
from .enums.history_item_type import HistoryItemTypeOrStr


class AlarmHistoryItem(SdkBaseModel):
    alarm_name: Optional[str] = Field(default=UNSET, alias="AlarmName")
    """The descriptive name for the alarm."""

    alarm_contributor_id: Optional[str] = Field(default=UNSET, alias="AlarmContributorId")
    """The unique identifier of the alarm contributor associated with this history item, if applicable."""

    alarm_type: Optional[AlarmTypeAmazonCloudWatchAmazonCloudwatchApiApiOrStr] = Field(default=UNSET, alias="AlarmType")
    """The type of alarm, either metric alarm or composite alarm."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The time stamp for the alarm history item."""

    history_item_type: Optional[HistoryItemTypeOrStr] = Field(default=UNSET, alias="HistoryItemType")
    """The type of alarm history item."""

    history_summary: Optional[str] = Field(default=UNSET, alias="HistorySummary")
    """A summary of the alarm history, in text format."""

    history_data: Optional[str] = Field(default=UNSET, alias="HistoryData")
    """Data about the alarm, in JSON format."""

    alarm_contributor_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="AlarmContributorAttributes")
    """A map of attributes that describe the alarm contributor associated with this history item, providing context
    about the contributor's characteristics at the time of the event."""


class AlarmHistoryItemDict(TypedDict):
    alarm_name: NotRequired[str]
    alarm_contributor_id: NotRequired[str]
    alarm_type: NotRequired[AlarmTypeAmazonCloudWatchAmazonCloudwatchApiApiOrStr]
    timestamp: NotRequired[RFC3339DateTime]
    history_item_type: NotRequired[HistoryItemTypeOrStr]
    history_summary: NotRequired[str]
    history_data: NotRequired[str]
    alarm_contributor_attributes: NotRequired[dict[str, str]]
