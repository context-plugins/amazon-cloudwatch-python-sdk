from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order_by import OrderByOrStr


class DescribeLogStreamsRequest(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group. You must include either logGroupIdentifier or logGroupName, but not both."""

    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """Specify either the name or ARN of the log group to view. If the log group is in a source account and you are
    using a monitoring account, you must use the log group ARN. You must include either logGroupIdentifier or
    logGroupName, but not both."""

    log_stream_name_prefix: Optional[str] = Field(default=UNSET, alias="logStreamNamePrefix")
    """The prefix to match. If orderBy is LastEventTime, you cannot specify this parameter."""

    order_by: Optional[OrderByOrStr] = Field(default=UNSET, alias="orderBy")
    """If the value is LogStreamName, the results are ordered by log stream name. If the value is LastEventTime, the
    results are ordered by the event time. The default value is LogStreamName. If you order the results by event time,
    you cannot specify the logStreamNamePrefix parameter. lastEventTimestamp represents the time of the most recent log
    event in the log stream in CloudWatch Logs. This number is expressed as the number of milliseconds after Jan 1, 1970
    00:00:00 UTC. lastEventTimestamp updates on an eventual consistency basis. It typically updates in less than an hour
    from ingestion, but in ra"""

    descending: Optional[bool] = UNSET
    """If the value is true, results are returned in descending order. If the value is to false, results are returned in
    ascending order. The default value is false."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. (You received this token from a previous call.)"""

    limit: Optional[int] = UNSET
    """The maximum number of items returned. If you don't specify a value, the default is up to 50 items."""


class DescribeLogStreamsRequestDict(TypedDict):
    log_group_name: NotRequired[str]
    log_group_identifier: NotRequired[str]
    log_stream_name_prefix: NotRequired[str]
    order_by: NotRequired[OrderByOrStr]
    descending: NotRequired[bool]
    next_token: NotRequired[str]
    limit: NotRequired[int]
