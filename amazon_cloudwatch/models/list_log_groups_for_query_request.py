from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLogGroupsForQueryRequest(SdkBaseModel):
    query_id: str = Field(alias="queryId")
    """The ID of the query to use. This query ID is from the response to your StartQuery operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Limits the number of returned log groups to the specified number."""


class ListLogGroupsForQueryRequestDict(TypedDict):
    query_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
