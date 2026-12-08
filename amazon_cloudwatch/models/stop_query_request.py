from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopQueryRequest(SdkBaseModel):
    query_id: str = Field(alias="queryId")
    """The ID number of the query to stop. To find this ID number, use DescribeQueries."""


class StopQueryRequestDict(TypedDict):
    query_id: str
