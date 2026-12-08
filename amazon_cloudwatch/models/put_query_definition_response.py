from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutQueryDefinitionResponse(SdkBaseModel):
    query_definition_id: Optional[str] = Field(default=UNSET, alias="queryDefinitionId")
    """The ID of the query definition."""


class PutQueryDefinitionResponseDict(TypedDict):
    query_definition_id: NotRequired[str]
