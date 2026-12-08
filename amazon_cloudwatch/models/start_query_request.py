from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_language_start_query_request import QueryLanguageStartQueryRequestOrStr


class StartQueryRequest(SdkBaseModel):
    query_language: Optional[QueryLanguageStartQueryRequestOrStr] = Field(default=UNSET, alias="queryLanguage")
    """Specify the query language to use for this query. The options are Logs Insights QL, OpenSearch PPL, and
    OpenSearch SQL. For more information about the query languages that CloudWatch Logs supports, see Supported query
    languages."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The log group on which to perform the query. A StartQuery operation must include exactly one of the following
    parameters: logGroupName, logGroupNames, or logGroupIdentifiers. The exception is queries using the OpenSearch
    Service SQL query language, where you specify the log group names inside the querystring instead of here."""

    log_group_names: Optional[list[str]] = Field(default=UNSET, alias="logGroupNames")
    """The list of log groups to be queried. You can include up to 50 log groups. A StartQuery operation must include
    exactly one of the following parameters: logGroupName, logGroupNames, or logGroupIdentifiers. The exception is
    queries using the OpenSearch Service SQL query language, where you specify the log group names inside the
    querystring instead of here."""

    log_group_identifiers: Optional[list[str]] = Field(default=UNSET, alias="logGroupIdentifiers")
    """The list of log groups to query. You can include up to 50 log groups. You can specify them by the log group name
    or ARN. If a log group that you're querying is in a source account and you're using a monitoring account, you must
    specify the ARN of the log group here. The query definition must also be defined in the monitoring account. If you
    specify an ARN, use the format arn:aws:logs:region:account-id:log-group:log_group_name Don't include an * at the
    end. A StartQuery operation must include exactly one of the following parameters: logGroupName, logGroupNames, or
    logGroupIdentifiers. The excep"""

    start_time: int = Field(alias="startTime")
    """The beginning of the time range to query. The range is inclusive, so the specified start time is included in the
    query. Specified as epoch time, the number of seconds since January 1, 1970, 00:00:00 UTC."""

    end_time: int = Field(alias="endTime")
    """The end of the time range to query. The range is inclusive, so the specified end time is included in the query.
    Specified as epoch time, the number of seconds since January 1, 1970, 00:00:00 UTC."""

    query_string: str = Field(alias="queryString")
    """The query string to use. For more information, see CloudWatch Logs Insights Query Syntax."""

    limit: Optional[int] = UNSET
    """The maximum number of log events to return from the query. The maximum limit is 100,000. The maximum events
    returned in a single GetQueryResults API call is 10,000 log events per request. You can retrieve up to 100,000 log
    event results from a query by paginating with the nextToken. 100,000 limit is only supported for Logs Insights QL
    and is currently not supported for PPL and SQL query languages."""


class StartQueryRequestDict(TypedDict):
    query_language: NotRequired[QueryLanguageStartQueryRequestOrStr]
    log_group_name: NotRequired[str]
    log_group_names: NotRequired[list[str]]
    log_group_identifiers: NotRequired[list[str]]
    start_time: int
    end_time: int
    query_string: str
    limit: NotRequired[int]
