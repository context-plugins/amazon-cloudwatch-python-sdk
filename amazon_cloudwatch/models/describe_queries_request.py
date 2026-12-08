from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_language_amazon_cloud_watch_query_api import QueryLanguageAmazonCloudWatchQueryApiOrStr
from .enums.status_amazon_cloud_watch_query_api import StatusAmazonCloudWatchQueryApiOrStr


class DescribeQueriesRequest(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """Limits the returned queries to only those for the specified log group."""

    status: Optional[StatusAmazonCloudWatchQueryApiOrStr] = UNSET
    """Limits the returned queries to only those that have the specified status. Valid values are Cancelled, Complete,
    Failed, Running, and Scheduled."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Limits the number of returned queries to the specified number."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    query_language: Optional[QueryLanguageAmazonCloudWatchQueryApiOrStr] = Field(default=UNSET, alias="queryLanguage")
    """Limits the returned queries to only the queries that use the specified query language."""


class DescribeQueriesRequestDict(TypedDict):
    log_group_name: NotRequired[str]
    status: NotRequired[StatusAmazonCloudWatchQueryApiOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    query_language: NotRequired[QueryLanguageAmazonCloudWatchQueryApiOrStr]
