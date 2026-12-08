from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_health_events_config import LocalHealthEventsConfig, LocalHealthEventsConfigDict


class HealthEventsConfig(SdkBaseModel):
    availability_score_threshold: Optional[float] = Field(default=UNSET, alias="AvailabilityScoreThreshold")
    """The health event threshold percentage set for availability scores."""

    performance_score_threshold: Optional[float] = Field(default=UNSET, alias="PerformanceScoreThreshold")
    """The health event threshold percentage set for performance scores."""

    availability_local_health_events_config: Optional[LocalHealthEventsConfig] = Field(
        default=UNSET, alias="AvailabilityLocalHealthEventsConfig"
    )
    performance_local_health_events_config: Optional[LocalHealthEventsConfig] = Field(
        default=UNSET, alias="PerformanceLocalHealthEventsConfig"
    )


class HealthEventsConfigDict(TypedDict):
    availability_score_threshold: NotRequired[float]
    performance_score_threshold: NotRequired[float]
    availability_local_health_events_config: NotRequired[LocalHealthEventsConfigDict]
    performance_local_health_events_config: NotRequired[LocalHealthEventsConfigDict]
