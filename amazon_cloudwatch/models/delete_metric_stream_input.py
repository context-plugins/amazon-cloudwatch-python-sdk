from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteMetricStreamInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the metric stream to delete."""


class DeleteMetricStreamInputDict(TypedDict):
    name: str
