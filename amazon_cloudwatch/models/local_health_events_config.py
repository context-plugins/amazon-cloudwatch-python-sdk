from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocalHealthEventsConfig(SdkBaseModel):
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of whether Internet Monitor creates a health event based on a threshold percentage set for a local
    health score. The status can be ENABLED or DISABLED."""

    health_score_threshold: Optional[float] = Field(default=UNSET, alias="HealthScoreThreshold")
    """The health event threshold percentage set for a local health score."""

    min_traffic_impact: Optional[float] = Field(default=UNSET, alias="MinTrafficImpact")
    """The minimum percentage of overall traffic for an application that must be impacted by an issue before Internet
    Monitor creates an event when a threshold is crossed for a local health score. If you don't set a minimum traffic
    impact threshold, the default value is 0.1%."""


class LocalHealthEventsConfigDict(TypedDict):
    status: NotRequired[str]
    health_score_threshold: NotRequired[float]
    min_traffic_impact: NotRequired[float]
