from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_info import QueryInfo, QueryInfoDict


class DescribeQueriesResponse(SdkBaseModel):
    queries: Optional[list[QueryInfo]] = UNSET
    """The list of queries that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeQueriesResponseDict(TypedDict):
    queries: NotRequired[list[QueryInfoDict]]
    next_token: NotRequired[str]
