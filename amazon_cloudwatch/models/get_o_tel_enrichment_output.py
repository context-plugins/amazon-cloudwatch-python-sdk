from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_cloud_watch_o_tel_enrichment_api import StatusAmazonCloudWatchOTelEnrichmentApiOrStr
from .o_tel_enrichment_metric_selector import OTelEnrichmentMetricSelector, OTelEnrichmentMetricSelectorDict


class GetOTelEnrichmentOutput(SdkBaseModel):
    status: StatusAmazonCloudWatchOTelEnrichmentApiOrStr = Field(alias="Status")
    """The status of OTel enrichment for the account. Valid values are Running (enrichment is enabled) and Stopped
    (enrichment is disabled)."""

    include_filters: Optional[list[OTelEnrichmentMetricSelector]] = Field(default=UNSET, alias="IncludeFilters")
    """The metric namespaces, and the metric names, that are enriched. This parameter is omitted when enrichment is
    stopped, and when enrichment is running with no include filters, which means that every supported namespace is in
    scope."""

    exclude_filters: Optional[list[OTelEnrichmentMetricSelector]] = Field(default=UNSET, alias="ExcludeFilters")
    """The metric namespaces, and the metric names, that are left unenriched. This parameter is omitted when enrichment
    is stopped, and when enrichment is running with no exclude filters, which means that nothing is excluded."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time that enrichment started for the account. This parameter is omitted when enrichment is
    stopped."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time that the enrichment configuration for the account was last stored."""


class GetOTelEnrichmentOutputDict(TypedDict):
    status: StatusAmazonCloudWatchOTelEnrichmentApiOrStr
    include_filters: NotRequired[list[OTelEnrichmentMetricSelectorDict]]
    exclude_filters: NotRequired[list[OTelEnrichmentMetricSelectorDict]]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
