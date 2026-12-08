from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartQueryResponse(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="queryId")
    """The unique ID of the query."""


class StartQueryResponseDict(TypedDict):
    query_id: NotRequired[str]
