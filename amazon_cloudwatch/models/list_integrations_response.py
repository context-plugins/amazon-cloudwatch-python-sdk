from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .integration_summary import IntegrationSummary, IntegrationSummaryDict


class ListIntegrationsResponse(SdkBaseModel):
    integration_summaries: Optional[list[IntegrationSummary]] = Field(default=UNSET, alias="integrationSummaries")
    """An array, where each object in the array contains information about one CloudWatch Logs integration in this
    account."""


class ListIntegrationsResponseDict(TypedDict):
    integration_summaries: NotRequired[list[IntegrationSummaryDict]]
