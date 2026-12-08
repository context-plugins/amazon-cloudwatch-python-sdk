from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_stream_entry import MetricStreamEntry, MetricStreamEntryDict


class ListMetricStreamsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that marks the start of the next batch of returned results. You can use this token in a subsequent
    operation to get the next batch of results."""

    entries: Optional[list[MetricStreamEntry]] = Field(default=UNSET, alias="Entries")
    """The array of metric stream information."""


class ListMetricStreamsOutputDict(TypedDict):
    next_token: NotRequired[str]
    entries: NotRequired[list[MetricStreamEntryDict]]
