from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_delete_rum_metric_definitions_error import (
    BatchDeleteRumMetricDefinitionsError,
    BatchDeleteRumMetricDefinitionsErrorDict,
)


class BatchDeleteRumMetricDefinitionsResponse(SdkBaseModel):
    errors: list[BatchDeleteRumMetricDefinitionsError] = Field(alias="Errors")
    """An array of error objects, if the operation caused any errors."""

    metric_definition_ids: Optional[list[str]] = Field(default=UNSET, alias="MetricDefinitionIds")
    """The IDs of the metric definitions that were deleted."""


class BatchDeleteRumMetricDefinitionsResponseDict(TypedDict):
    errors: list[BatchDeleteRumMetricDefinitionsErrorDict]
    metric_definition_ids: NotRequired[list[str]]
