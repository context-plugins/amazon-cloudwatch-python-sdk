from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetQueryStatusOutput(SdkBaseModel):
    status: str = Field(alias="Status")
    """The current status for a query."""


class GetQueryStatusOutputDict(TypedDict):
    status: str
