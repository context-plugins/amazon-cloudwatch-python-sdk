from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_definition import QueryDefinition, QueryDefinitionDict


class DescribeQueryDefinitionsResponse(SdkBaseModel):
    query_definitions: Optional[list[QueryDefinition]] = Field(default=UNSET, alias="queryDefinitions")
    """The list of query definitions that match your request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class DescribeQueryDefinitionsResponseDict(TypedDict):
    query_definitions: NotRequired[list[QueryDefinitionDict]]
    next_token: NotRequired[str]
