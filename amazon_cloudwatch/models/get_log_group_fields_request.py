from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetLogGroupFieldsRequest(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group to search. You must include either logGroupIdentifier or logGroupName, but not both."""

    time: Optional[int] = UNSET
    """The time to set as the center of the query. If you specify time, the 8 minutes before and 8 minutes after this
    time are searched. If you omit time, the most recent 15 minutes up to the current time are searched. The time value
    is specified as epoch time, which is the number of seconds since January 1, 1970, 00:00:00 UTC."""

    log_group_identifier: Optional[str] = Field(default=UNSET, alias="logGroupIdentifier")
    """Specify either the name or ARN of the log group to view. If the log group is in a source account and you are
    using a monitoring account, you must specify the ARN. You must include either logGroupIdentifier or logGroupName,
    but not both."""


class GetLogGroupFieldsRequestDict(TypedDict):
    log_group_name: NotRequired[str]
    time: NotRequired[int]
    log_group_identifier: NotRequired[str]
