from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopMetricStreamsInput(SdkBaseModel):
    names: list[str] = Field(alias="Names")
    """The array of the names of metric streams to stop streaming. This is an "all or nothing" operation. If you do not
    have permission to access all of the metric streams that you list here, then none of the streams that you list in
    the operation will stop streaming."""


class StopMetricStreamsInputDict(TypedDict):
    names: list[str]
