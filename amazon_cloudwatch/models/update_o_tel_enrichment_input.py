from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .o_tel_enrichment_metric_selector import OTelEnrichmentMetricSelector, OTelEnrichmentMetricSelectorDict


class UpdateOTelEnrichmentInput(SdkBaseModel):
    include_filters: Optional[list[OTelEnrichmentMetricSelector]] = Field(default=UNSET, alias="IncludeFilters")
    """The metric namespaces, and the metric names, to enrich. If this parameter is omitted, every namespace that Amazon
    CloudWatch supports for enrichment is in scope. A maximum of 100 filters is allowed across IncludeFilters and
    ExcludeFilters combined."""

    exclude_filters: Optional[list[OTelEnrichmentMetricSelector]] = Field(default=UNSET, alias="ExcludeFilters")
    """The metric namespaces, and the metric names, to leave unenriched. If this parameter is omitted, nothing is
    excluded. Amazon CloudWatch applies ExcludeFilters after IncludeFilters, so a metric that both parameters match is
    not enriched. A maximum of 100 filters is allowed across IncludeFilters and ExcludeFilters combined."""


class UpdateOTelEnrichmentInputDict(TypedDict):
    include_filters: NotRequired[list[OTelEnrichmentMetricSelectorDict]]
    exclude_filters: NotRequired[list[OTelEnrichmentMetricSelectorDict]]
