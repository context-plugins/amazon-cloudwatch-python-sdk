from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_level_objective_summary import ServiceLevelObjectiveSummary, ServiceLevelObjectiveSummaryDict


class ListServiceLevelObjectivesOutput(SdkBaseModel):
    slo_summaries: Optional[list[ServiceLevelObjectiveSummary]] = Field(default=UNSET, alias="SloSummaries")
    """An array of structures, where each structure contains information about one SLO."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Include this value in your next use of this API to get next set of service level objectives."""


class ListServiceLevelObjectivesOutputDict(TypedDict):
    slo_summaries: NotRequired[list[ServiceLevelObjectiveSummaryDict]]
    next_token: NotRequired[str]
