from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataSource(SdkBaseModel):
    name: str
    """The name of the data source."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the data source."""


class DataSourceDict(TypedDict):
    name: str
    type_: NotRequired[str]
