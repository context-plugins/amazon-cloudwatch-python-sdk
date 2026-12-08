from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_rum_metric_definitions_error import (
    BatchCreateRumMetricDefinitionsError,
    BatchCreateRumMetricDefinitionsErrorDict,
)
from .metric_definition import MetricDefinition, MetricDefinitionDict


class BatchCreateRumMetricDefinitionsResponse(SdkBaseModel):
    errors: list[BatchCreateRumMetricDefinitionsError] = Field(alias="Errors")
    """An array of error objects, if the operation caused any errors."""

    metric_definitions: Optional[list[MetricDefinition]] = Field(default=UNSET, alias="MetricDefinitions")
    """An array of structures that define the extended metrics."""


class BatchCreateRumMetricDefinitionsResponseDict(TypedDict):
    errors: list[BatchCreateRumMetricDefinitionsErrorDict]
    metric_definitions: NotRequired[list[MetricDefinitionDict]]
