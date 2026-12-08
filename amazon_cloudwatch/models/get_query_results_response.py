from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_language import QueryLanguageOrStr
from .enums.status_get_query_results_response import StatusGetQueryResultsResponseOrStr
from .query_statistics import QueryStatistics, QueryStatisticsDict
from .result_field import ResultField, ResultFieldDict


class GetQueryResultsResponse(SdkBaseModel):
    query_language: Optional[QueryLanguageOrStr] = Field(default=UNSET, alias="queryLanguage")
    """The query language used for this query. For more information about the query languages that CloudWatch Logs
    supports, see Supported query languages."""

    results: Optional[list[list[ResultField]]] = UNSET
    """The log events that matched the query criteria during the most recent time it ran. The results value is an array
    of arrays. Each log event is one object in the top-level array. Each of these log event objects is an array of
    field/value pairs."""

    statistics: Optional[QueryStatistics] = UNSET
    status: Optional[StatusGetQueryResultsResponseOrStr] = UNSET
    """The status of the most recent running of the query. Possible values are Cancelled, Complete, Failed, Running,
    Scheduled, Timeout, and Unknown. Queries time out after 60 minutes of runtime. To avoid having your queries time
    out, reduce the time range being searched or partition your query into a number of queries."""

    encryption_key: Optional[str] = Field(default=UNSET, alias="encryptionKey")
    """If you associated an KMS key with the CloudWatch Logs Insights query results in this account, this field displays
    the ARN of the key that's used to encrypt the query results when StartQuery stores them."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more log events remaining in the results, the response includes a nextToken. You can use this token
    in a subsequent GetQueryResults request to get the next set of results. You can retrieve up to 100,000 log event
    results from a query by paginating with this token. This is only supported for Logs Insights QL and is currently not
    supported for PPL and SQL query languages."""


class GetQueryResultsResponseDict(TypedDict):
    query_language: NotRequired[QueryLanguageOrStr]
    results: NotRequired[list[list[ResultFieldDict]]]
    statistics: NotRequired[QueryStatisticsDict]
    status: NotRequired[StatusGetQueryResultsResponseOrStr]
    encryption_key: NotRequired[str]
    next_token: NotRequired[str]
