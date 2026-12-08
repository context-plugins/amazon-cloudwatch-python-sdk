from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.alarm_type_describe_alarm_history_input import AlarmTypeDescribeAlarmHistoryInputOrStr
from .enums.history_item_type_describe_alarm_history_input import HistoryItemTypeDescribeAlarmHistoryInputOrStr
from .enums.scan_by import ScanByOrStr


class DescribeAlarmHistoryInput(SdkBaseModel):
    alarm_name: Optional[str] = Field(default=UNSET, alias="AlarmName")
    """The name of the alarm."""

    alarm_contributor_id: Optional[str] = Field(default=UNSET, alias="AlarmContributorId")
    """The unique identifier of a specific alarm contributor to filter the alarm history results."""

    alarm_types: Optional[list[AlarmTypeDescribeAlarmHistoryInputOrStr]] = Field(default=UNSET, alias="AlarmTypes")
    """Use this parameter to specify whether you want the operation to return metric alarms, composite alarms, or log
    alarms. If you omit this parameter, only metric alarms are returned."""

    history_item_type: Optional[HistoryItemTypeDescribeAlarmHistoryInputOrStr] = Field(
        default=UNSET, alias="HistoryItemType"
    )
    """The type of alarm histories to retrieve."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The starting date to retrieve alarm history."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The ending date to retrieve alarm history."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of alarm history records to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call to indicate that there is more data available."""

    scan_by: Optional[ScanByOrStr] = Field(default=UNSET, alias="ScanBy")
    """Specified whether to return the newest or oldest alarm history first. Specify TimestampDescending to have the
    newest event history returned first, and specify TimestampAscending to have the oldest history returned first."""


class DescribeAlarmHistoryInputDict(TypedDict):
    alarm_name: NotRequired[str]
    alarm_contributor_id: NotRequired[str]
    alarm_types: NotRequired[list[AlarmTypeDescribeAlarmHistoryInputOrStr]]
    history_item_type: NotRequired[HistoryItemTypeDescribeAlarmHistoryInputOrStr]
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    max_records: NotRequired[int]
    next_token: NotRequired[str]
    scan_by: NotRequired[ScanByOrStr]
