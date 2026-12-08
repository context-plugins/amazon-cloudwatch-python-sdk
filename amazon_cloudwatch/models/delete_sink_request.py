from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteSinkRequest(SdkBaseModel):
    identifier: str = Field(alias="Identifier")
    """The ARN of the sink to delete."""


class DeleteSinkRequestDict(TypedDict):
    identifier: str
