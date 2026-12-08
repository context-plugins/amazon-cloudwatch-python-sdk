from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .metric_definition_request import MetricDefinitionRequest, MetricDefinitionRequestDict


class BatchCreateRumMetricDefinitionsError(SdkBaseModel):
    metric_definition: MetricDefinitionRequest = Field(alias="MetricDefinition")
    error_code: str = Field(alias="ErrorCode")
    """The error code."""

    error_message: str = Field(alias="ErrorMessage")
    """The error message for this metric definition."""


class BatchCreateRumMetricDefinitionsErrorDict(TypedDict):
    metric_definition: MetricDefinitionRequestDict
    error_code: str
    error_message: str
