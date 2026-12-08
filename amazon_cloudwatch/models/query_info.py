from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_language_query_info import QueryLanguageQueryInfoOrStr
from .enums.status_query_info import StatusQueryInfoOrStr


class QueryInfo(SdkBaseModel):
    query_language: Optional[QueryLanguageQueryInfoOrStr] = Field(default=UNSET, alias="queryLanguage")
    """The query language used for this query. For more information about the query languages that CloudWatch Logs
    supports, see Supported query languages."""

    query_id: Optional[str] = Field(default=UNSET, alias="queryId")
    """The unique ID number of this query."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The query string used in this query."""

    status: Optional[StatusQueryInfoOrStr] = UNSET
    """The status of this query. Possible values are Cancelled, Complete, Failed, Running, Scheduled, and Unknown."""

    create_time: Optional[int] = Field(default=UNSET, alias="createTime")
    """The date and time that this query was created."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group scanned by this query."""

    query_duration: Optional[int] = Field(default=UNSET, alias="queryDuration")
    """The duration in milliseconds that the query took to execute."""

    bytes_scanned: Optional[float] = Field(default=UNSET, alias="bytesScanned")
    """The total number of bytes scanned by the query. This indicates the cost associated with the query."""

    user_identity: Optional[str] = Field(default=UNSET, alias="userIdentity")
    """The ARN of the user who ran the query."""


class QueryInfoDict(TypedDict):
    query_language: NotRequired[QueryLanguageQueryInfoOrStr]
    query_id: NotRequired[str]
    query_string: NotRequired[str]
    status: NotRequired[StatusQueryInfoOrStr]
    create_time: NotRequired[int]
    log_group_name: NotRequired[str]
    query_duration: NotRequired[int]
    bytes_scanned: NotRequired[float]
    user_identity: NotRequired[str]
