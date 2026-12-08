from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricSource(SdkBaseModel):
    metric_source_key_attributes: dict[str, str] = Field(alias="MetricSourceKeyAttributes")
    """Key attributes that identify the metric source."""

    metric_source_attributes: Optional[dict[str, str]] = Field(default=UNSET, alias="MetricSourceAttributes")
    """Additional attributes for the metric source."""


class MetricSourceDict(TypedDict):
    metric_source_key_attributes: dict[str, str]
    metric_source_attributes: NotRequired[dict[str, str]]
