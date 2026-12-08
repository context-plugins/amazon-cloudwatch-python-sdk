from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.query_language import QueryLanguageOrStr


class DescribeQueryDefinitionsRequest(SdkBaseModel):
    query_language: Optional[QueryLanguageOrStr] = Field(default=UNSET, alias="queryLanguage")
    """The query language used for this query. For more information about the query languages that CloudWatch Logs
    supports, see Supported query languages."""

    query_definition_name_prefix: Optional[str] = Field(default=UNSET, alias="queryDefinitionNamePrefix")
    """Use this parameter to filter your results to only the query definitions that have names that start with the
    prefix you specify."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Limits the number of returned query definitions to the specified number."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeQueryDefinitionsRequestDict(TypedDict):
    query_language: NotRequired[QueryLanguageOrStr]
    query_definition_name_prefix: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
