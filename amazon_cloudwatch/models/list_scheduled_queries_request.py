from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.schedule_type_list_scheduled_queries_request import ScheduleTypeListScheduledQueriesRequestOrStr
from .enums.state_list_scheduled_queries_request import StateListScheduledQueriesRequestOrStr


class ListScheduledQueriesRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of scheduled queries to return. Valid range is 1 to 1000."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    state: Optional[StateListScheduledQueriesRequestOrStr] = UNSET
    """Filter scheduled queries by state. Valid values are ENABLED and DISABLED. If not specified, all scheduled queries
    are returned."""

    schedule_type: Optional[ScheduleTypeListScheduledQueriesRequestOrStr] = Field(default=UNSET, alias="scheduleType")
    """Filter scheduled queries by schedule type. Valid values are CUSTOMER_MANAGED and AWS_MANAGED. If not specified,
    scheduled queries of all schedule types are returned."""


class ListScheduledQueriesRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    state: NotRequired[StateListScheduledQueriesRequestOrStr]
    schedule_type: NotRequired[ScheduleTypeListScheduledQueriesRequestOrStr]
