from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AvailabilityMeasurement(SdkBaseModel):
    experience_score: Optional[float] = Field(default=UNSET, alias="ExperienceScore")
    """Experience scores, or health scores are calculated for different geographic and network provider combinations
    (that is, different granularities) and also summed into global scores. If you view performance or availability
    scores without filtering for any specific geography or service provider, Amazon CloudWatch Internet Monitor provides
    global health scores. The Amazon CloudWatch Internet Monitor chapter in the CloudWatch User Guide includes detailed
    information about how Internet Monitor calculates health scores, including performance and availability scores, and
    when it creates and resolves h"""

    percent_of_total_traffic_impacted: Optional[float] = Field(default=UNSET, alias="PercentOfTotalTrafficImpacted")
    """The impact on total traffic that a health event has, in increased latency or reduced availability. This is the
    percentage of how much latency has increased or availability has decreased during the event, compared to what is
    typical for traffic from this client location to the Amazon Web Services location using this client network. For
    information about how Internet Monitor calculates impact, see How Internet Monitor works in the Amazon CloudWatch
    Internet Monitor section of the Amazon CloudWatch User Guide."""

    percent_of_client_location_impacted: Optional[float] = Field(default=UNSET, alias="PercentOfClientLocationImpacted")
    """The percentage of impact caused by a health event for client location traffic globally. For information about how
    Internet Monitor calculates impact, see Inside Internet Monitor in the Amazon CloudWatch Internet Monitor section of
    the Amazon CloudWatch User Guide."""


class AvailabilityMeasurementDict(TypedDict):
    experience_score: NotRequired[float]
    percent_of_total_traffic_impacted: NotRequired[float]
    percent_of_client_location_impacted: NotRequired[float]
