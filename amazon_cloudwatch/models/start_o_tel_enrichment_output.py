from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .o_tel_enrichment_metric_selector import OTelEnrichmentMetricSelector, OTelEnrichmentMetricSelectorDict


class StartOTelEnrichmentOutput(SdkBaseModel):
    include_filters: Optional[list[OTelEnrichmentMetricSelector]] = Field(default=UNSET, alias="IncludeFilters")
    """The include filters that are stored for the account."""

    exclude_filters: Optional[list[OTelEnrichmentMetricSelector]] = Field(default=UNSET, alias="ExcludeFilters")
    """The exclude filters that are stored for the account."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that enrichment started for the account."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the enrichment configuration for the account was last stored."""


class StartOTelEnrichmentOutputDict(TypedDict):
    include_filters: NotRequired[list[OTelEnrichmentMetricSelectorDict]]
    exclude_filters: NotRequired[list[OTelEnrichmentMetricSelectorDict]]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
