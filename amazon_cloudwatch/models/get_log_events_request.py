from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLogEventsRequest(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group. You must include either logGroupIdentifier or logGroupName, but not both."""

    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """Specify either the name or ARN of the log group to view events from. If the log group is in a source account and
    you are using a monitoring account, you must use the log group ARN. You must include either logGroupIdentifier or
    logGroupName, but not both."""

    log_stream_name: str = Field(alias="logStreamName")
    """The name of the log stream."""

    start_time: Optional[int] = Field(default=UNSET, alias="startTime")
    """The start of the time range, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. Events with
    a timestamp equal to this time or later than this time are included. Events with a timestamp earlier than this time
    are not included. Set startTime explicitly to reduce the chances of empty pages in the response."""

    end_time: Optional[int] = Field(default=UNSET, alias="endTime")
    """The end of the time range, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC. Events with a
    timestamp equal to or later than this time are not included."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    limit: Optional[int] = UNSET
    """The maximum number of log events returned. If you don't specify a limit, the default is as many log events as can
    fit in a response size of 1 MB (up to 10,000 log events)."""

    start_from_head: Optional[bool] = Field(default=UNSET, alias="startFromHead")
    """If the value is true, the earliest log events are returned first. If the value is false, the latest log events
    are returned first. The default value is false. If you are using a previous nextForwardToken value as the nextToken
    in this operation, you must specify true for startFromHead."""

    unmask: Optional[bool] = UNSET
    """Specify true to display the log event fields with all sensitive data unmasked and visible. The default is false.
    To use this operation with this parameter, you must be signed into an account with the logs:Unmask permission."""


class GetLogEventsRequestDict(TypedDict):
    log_group_name: NotRequired[str]
    log_group_identifier: NotRequired[str]
    log_stream_name: str
    start_time: NotRequired[int]
    end_time: NotRequired[int]
    next_token: NotRequired[str]
    limit: NotRequired[int]
    start_from_head: NotRequired[bool]
    unmask: NotRequired[bool]
