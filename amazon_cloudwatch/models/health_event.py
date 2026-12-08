from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .impacted_location import ImpactedLocation, ImpactedLocationDict


class HealthEvent(SdkBaseModel):
    event_arn: str = Field(alias="EventArn")
    """The Amazon Resource Name (ARN) of the event."""

    event_id: str = Field(alias="EventId")
    """The internally-generated identifier of a specific network traffic impairment health event."""

    started_at: str = Field(alias="StartedAt")
    """When a health event started."""

    ended_at: Optional[str] = Field(default=UNSET, alias="EndedAt")
    """The time when a health event ended. If the health event is still active, then the end time is not set."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """When the health event was created."""

    last_updated_at: str = Field(alias="LastUpdatedAt")
    """When the health event was last updated."""

    impacted_locations: list[ImpactedLocation] = Field(alias="ImpactedLocations")
    """The locations impacted by the health event."""

    status: str = Field(alias="Status")
    """The status of a health event."""

    percent_of_total_traffic_impacted: Optional[float] = Field(default=UNSET, alias="PercentOfTotalTrafficImpacted")
    """The impact on total traffic that a health event has, in increased latency or reduced availability. This is the
    percentage of how much latency has increased or availability has decreased during the event, compared to what is
    typical for traffic from this client location to the Amazon Web Services location using this client network."""

    impact_type: str = Field(alias="ImpactType")
    """The type of impairment for a health event."""

    health_score_threshold: Optional[float] = Field(default=UNSET, alias="HealthScoreThreshold")
    """The value of the threshold percentage for performance or availability that was configured when Amazon CloudWatch
    Internet Monitor created the health event."""


class HealthEventDict(TypedDict):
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
