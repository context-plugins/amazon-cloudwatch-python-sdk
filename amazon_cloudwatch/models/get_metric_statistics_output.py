from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datapoint import Datapoint, DatapointDict


class GetMetricStatisticsOutput(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """A label for the specified metric."""

    datapoints: Optional[list[Datapoint]] = Field(default=UNSET, alias="Datapoints")
    """The data points for the specified metric."""


class GetMetricStatisticsOutputDict(TypedDict):
    label: NotRequired[str]
    datapoints: NotRequired[list[DatapointDict]]
