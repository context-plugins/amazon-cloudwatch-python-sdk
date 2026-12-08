from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_transformation import MetricTransformation, MetricTransformationDict


class MetricFilter(SdkBaseModel):
    filter_name: Optional[str] = Field(default=UNSET, alias="filterName")
    """The name of the metric filter."""

    filter_pattern: Optional[str] = Field(default=UNSET, alias="filterPattern")
    metric_transformations: Optional[list[MetricTransformation]] = Field(default=UNSET, alias="metricTransformations")
    """The metric transformations."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The creation time of the metric filter, expressed as the number of milliseconds after Jan 1, 1970 00:00:00
    UTC."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group."""

    apply_on_transformed_logs: Optional[bool] = Field(default=UNSET, alias="applyOnTransformedLogs")
    """This parameter is valid only for log groups that have an active log transformer. For more information about log
    transformers, see PutTransformer. If this value is true, the metric filter is applied on the transformed version of
    the log events instead of the original ingested log events."""

    field_selection_criteria: Optional[str] = Field(default=UNSET, alias="fieldSelectionCriteria")
    """The filter expression that specifies which log events are processed by this metric filter based on system fields.
    Returns the fieldSelectionCriteria value if it was specified when the metric filter was created."""

    emit_system_field_dimensions: Optional[list[str]] = Field(default=UNSET, alias="emitSystemFieldDimensions")
    """The list of system fields that are emitted as additional dimensions in the generated metrics. Returns the
    emitSystemFieldDimensions value if it was specified when the metric filter was created."""


class MetricFilterDict(TypedDict):
    filter_name: NotRequired[str]
    filter_pattern: NotRequired[str]
    metric_transformations: NotRequired[list[MetricTransformationDict]]
    creation_time: NotRequired[int]
    log_group_name: NotRequired[str]
    apply_on_transformed_logs: NotRequired[bool]
    field_selection_criteria: NotRequired[str]
    emit_system_field_dimensions: NotRequired[list[str]]
