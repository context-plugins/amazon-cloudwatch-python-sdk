from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDeleteRumMetricDefinitionsError(SdkBaseModel):
    metric_definition_id: str = Field(alias="MetricDefinitionId")
    """The ID of the metric definition that caused this error."""

    error_code: str = Field(alias="ErrorCode")
    """The error code."""

    error_message: str = Field(alias="ErrorMessage")
    """The error message for this metric definition."""


class BatchDeleteRumMetricDefinitionsErrorDict(TypedDict):
    metric_definition_id: str
    error_code: str
    error_message: str
