from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteQueryDefinitionRequest(SdkBaseModel):
    query_definition_id: str = Field(alias="queryDefinitionId")
    """The ID of the query definition that you want to delete. You can use DescribeQueryDefinitions to retrieve the IDs
    of your saved query definitions."""


class DeleteQueryDefinitionRequestDict(TypedDict):
    query_definition_id: str
