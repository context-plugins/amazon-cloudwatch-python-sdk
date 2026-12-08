from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartMetricStreamsInput(SdkBaseModel):
    names: list[str] = Field(alias="Names")
    """The array of the names of metric streams to start streaming. This is an "all or nothing" operation. If you do not
    have permission to access all of the metric streams that you list here, then none of the streams that you list in
    the operation will start streaming."""


class StartMetricStreamsInputDict(TypedDict):
    names: list[str]
