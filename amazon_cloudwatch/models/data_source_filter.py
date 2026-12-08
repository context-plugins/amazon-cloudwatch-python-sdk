from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSourceFilter(SdkBaseModel):
    name: str
    """The name pattern to filter data sources by."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type pattern to filter data sources by."""


class DataSourceFilterDict(TypedDict):
    name: str
    type_: NotRequired[str]
