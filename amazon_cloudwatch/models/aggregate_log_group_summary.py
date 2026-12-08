from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grouping_identifier import GroupingIdentifier, GroupingIdentifierDict


class AggregateLogGroupSummary(SdkBaseModel):
    log_group_count: Optional[int] = Field(default=UNSET, alias="logGroupCount")
    """The number of log groups in this aggregate summary group."""

    grouping_identifiers: Optional[list[GroupingIdentifier]] = Field(default=UNSET, alias="groupingIdentifiers")
    """An array of key-value pairs that identify the data source characteristics used to group the log groups. The size
    and content of this array depends on the groupBy parameter specified in the request."""


class AggregateLogGroupSummaryDict(TypedDict):
    log_group_count: NotRequired[int]
    grouping_identifiers: NotRequired[list[GroupingIdentifierDict]]
