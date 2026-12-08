from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_transformation import MetricTransformation, MetricTransformationDict


class PutMetricFilterRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    filter_name: str = Field(alias="filterName")
    """A name for the metric filter."""

    filter_pattern: str = Field(alias="filterPattern")
    """A filter pattern for extracting metric data out of ingested log events."""

    metric_transformations: list[MetricTransformation] = Field(alias="metricTransformations")
    """A collection of information that defines how metric data gets emitted."""

    apply_on_transformed_logs: Optional[bool] = Field(default=UNSET, alias="applyOnTransformedLogs")
    """This parameter is valid only for log groups that have an active log transformer. For more information about log
    transformers, see PutTransformer. If the log group uses either a log-group level or account-level transformer, and
    you specify true, the metric filter will be applied on the transformed version of the log events instead of the
    original ingested log events."""

    field_selection_criteria: Optional[str] = Field(default=UNSET, alias="fieldSelectionCriteria")
    """A filter expression that specifies which log events should be processed by this metric filter based on system
    fields such as source account and source region. Uses selection criteria syntax with operators like =, !=, AND, OR,
    IN, NOT IN. Example: @aws.region = "us-east-1" or @aws.account IN ["123456789012", "987654321098"]. Maximum length:
    2000 characters."""

    emit_system_field_dimensions: Optional[list[str]] = Field(default=UNSET, alias="emitSystemFieldDimensions")
    """A list of system fields to emit as additional dimensions in the generated metrics. Valid values are @aws.account
    and @aws.region. These dimensions help identify the source of centralized log data and count toward the total
    dimension limit for metric filters."""


class PutMetricFilterRequestDict(TypedDict):
    log_group_name: str
    filter_name: str
    filter_pattern: str
    metric_transformations: list[MetricTransformationDict]
    apply_on_transformed_logs: NotRequired[bool]
    field_selection_criteria: NotRequired[str]
    emit_system_field_dimensions: NotRequired[list[str]]
