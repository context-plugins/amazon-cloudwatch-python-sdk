from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartQueryOutput(SdkBaseModel):
    query_id: str = Field(alias="QueryId")
    """The internally-generated identifier of a specific query."""


class StartQueryOutputDict(TypedDict):
    query_id: str
