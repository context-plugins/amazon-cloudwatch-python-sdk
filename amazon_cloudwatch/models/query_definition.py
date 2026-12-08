from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_language import QueryLanguageOrStr
from .query_parameter import QueryParameter, QueryParameterDict


class QueryDefinition(SdkBaseModel):
    query_language: Optional[QueryLanguageOrStr] = Field(default=UNSET, alias="queryLanguage")
    """The query language used for this query. For more information about the query languages that CloudWatch Logs
    supports, see Supported query languages."""

    query_definition_id: Optional[str] = Field(default=UNSET, alias="queryDefinitionId")
    """The unique ID of the query definition."""

    name: Optional[str] = UNSET
    """The name of the query definition."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The query string to use for this definition. For more information, see CloudWatch Logs Insights Query Syntax."""

    last_modified: Optional[int] = Field(default=UNSET, alias="lastModified")
    """The date that the query definition was most recently modified."""

    log_group_names: Optional[list[str]] = Field(default=UNSET, alias="logGroupNames")
    """If this query definition contains a list of log groups that it is limited to, that list appears here."""

    parameters: Optional[list[QueryParameter]] = UNSET
    """If this query definition contains a list of query parameters that define placeholder variables for the query
    string, that list appears here."""


class QueryDefinitionDict(TypedDict):
    query_language: NotRequired[QueryLanguageOrStr]
    query_definition_id: NotRequired[str]
    name: NotRequired[str]
    query_string: NotRequired[str]
    last_modified: NotRequired[int]
    log_group_names: NotRequired[list[str]]
    parameters: NotRequired[list[QueryParameterDict]]
