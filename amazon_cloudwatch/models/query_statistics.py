from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryStatistics(SdkBaseModel):
    records_matched: Optional[float] = Field(default=UNSET, alias="recordsMatched")
    """The number of log events that matched the query string."""

    records_scanned: Optional[float] = Field(default=UNSET, alias="recordsScanned")
    """The total number of log events scanned during the query."""

    estimated_records_skipped: Optional[float] = Field(default=UNSET, alias="estimatedRecordsSkipped")
    """An estimate of the number of log events that were skipped when processing this query, because the query contained
    an indexed field. Skipping these entries lowers query costs and improves the query performance time. For more
    information about field indexes, see PutIndexPolicy."""

    bytes_scanned: Optional[float] = Field(default=UNSET, alias="bytesScanned")
    """The total number of bytes in the log events scanned during the query."""

    estimated_bytes_skipped: Optional[float] = Field(default=UNSET, alias="estimatedBytesSkipped")
    """An estimate of the number of bytes in the log events that were skipped when processing this query, because the
    query contained an indexed field. Skipping these entries lowers query costs and improves the query performance time.
    For more information about field indexes, see PutIndexPolicy."""

    log_groups_scanned: Optional[float] = Field(default=UNSET, alias="logGroupsScanned")
    """The number of log groups that were scanned by this query."""

    result_count: Optional[float] = Field(default=UNSET, alias="resultCount")
    """The number of rows in the final query result set. This value represents the total number of output rows across
    all pages. For queries that include post-aggregation filters (such as stats count(*) by field | filter count >
    threshold), this value might be less than recordsMatched. It reflects only the rows that survived all operations in
    the query."""


class QueryStatisticsDict(TypedDict):
    records_matched: NotRequired[float]
    records_scanned: NotRequired[float]
    estimated_records_skipped: NotRequired[float]
    bytes_scanned: NotRequired[float]
    estimated_bytes_skipped: NotRequired[float]
    log_groups_scanned: NotRequired[float]
    result_count: NotRequired[float]
