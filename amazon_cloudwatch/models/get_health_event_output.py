from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .impacted_location import ImpactedLocation, ImpactedLocationDict


class GetHealthEventOutput(SdkBaseModel):
    event_arn: str = Field(alias="EventArn")
    """The Amazon Resource Name (ARN) of the event."""

    event_id: str = Field(alias="EventId")
    """The internally-generated identifier of a health event."""

    started_at: str = Field(alias="StartedAt")
    """The time when a health event started."""

    ended_at: Optional[str] = Field(default=UNSET, alias="EndedAt")
    """The time when a health event was resolved. If the health event is still active, the end time is not set."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """The time when a health event was created."""

    last_updated_at: str = Field(alias="LastUpdatedAt")
    """The time when a health event was last updated or recalculated."""

    impacted_locations: list[ImpactedLocation] = Field(alias="ImpactedLocations")
    """The locations affected by a health event."""

    status: str = Field(alias="Status")
    """The status of a health event."""

    percent_of_total_traffic_impacted: Optional[float] = Field(default=UNSET, alias="PercentOfTotalTrafficImpacted")
    """The impact on total traffic that a health event has, in increased latency or reduced availability. This is the
    percentage of how much latency has increased or availability has decreased during the event, compared to what is
    typical for traffic from this client location to the Amazon Web Services location using this client network."""

    impact_type: str = Field(alias="ImpactType")
    """The type of impairment of a specific health event."""

    health_score_threshold: Optional[float] = Field(default=UNSET, alias="HealthScoreThreshold")
    """The threshold percentage for a health score that determines, along with other configuration information, when
    Internet Monitor creates a health event when there's an internet issue that affects your application end users."""


class GetHealthEventOutputDict(TypedDict):
    event_arn: str
    event_id: str
    started_at: str
    ended_at: NotRequired[str]
    created_at: NotRequired[str]
    last_updated_at: str
    impacted_locations: list[ImpactedLocationDict]
    status: str
    percent_of_total_traffic_impacted: NotRequired[float]
    impact_type: str
    health_score_threshold: NotRequired[float]
