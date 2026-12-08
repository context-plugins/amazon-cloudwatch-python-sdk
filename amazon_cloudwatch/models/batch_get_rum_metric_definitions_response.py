from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_definition import MetricDefinition, MetricDefinitionDict


class BatchGetRumMetricDefinitionsResponse(SdkBaseModel):
    metric_definitions: Optional[list[MetricDefinition]] = Field(default=UNSET, alias="MetricDefinitions")
    """An array of structures that display information about the metrics that are sent by the specified app monitor to
    the specified destination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent operation to retrieve the next set of results."""


class BatchGetRumMetricDefinitionsResponseDict(TypedDict):
    metric_definitions: NotRequired[list[MetricDefinitionDict]]
    next_token: NotRequired[str]
