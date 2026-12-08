from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetMetricStreamInput(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the metric stream to retrieve information about."""


class GetMetricStreamInputDict(TypedDict):
    name: str
