from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_destination_summary import MetricDestinationSummary, MetricDestinationSummaryDict


class ListRumMetricsDestinationsResponse(SdkBaseModel):
    destinations: Optional[list[MetricDestinationSummary]] = Field(default=UNSET, alias="Destinations")
    """The list of CloudWatch RUM extended metrics destinations associated with the app monitor that you specified."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent operation to retrieve the next set of results."""


class ListRumMetricsDestinationsResponseDict(TypedDict):
    destinations: NotRequired[list[MetricDestinationSummaryDict]]
    next_token: NotRequired[str]
