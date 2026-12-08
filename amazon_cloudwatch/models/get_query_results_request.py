from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetQueryResultsRequest(SdkBaseModel):
    query_id: str = Field(alias="queryId")
    """The ID number of the query."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of items to return. The token expires after 1 hour."""

    max_items: Optional[int] = Field(default=UNSET, alias="maxItems")
    """The maximum number of log events to return in the response. The maximum is 10,000 log events per request. You can
    retrieve up to 100,000 log event results from a query by paginating with the nextToken."""


class GetQueryResultsRequestDict(TypedDict):
    query_id: str
    next_token: NotRequired[str]
    max_items: NotRequired[int]
