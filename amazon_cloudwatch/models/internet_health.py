from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_measurement import AvailabilityMeasurement, AvailabilityMeasurementDict
from .performance_measurement import PerformanceMeasurement, PerformanceMeasurementDict


class InternetHealth(SdkBaseModel):
    availability: Optional[AvailabilityMeasurement] = Field(default=UNSET, alias="Availability")
    performance: Optional[PerformanceMeasurement] = Field(default=UNSET, alias="Performance")


class InternetHealthDict(TypedDict):
    availability: NotRequired[AvailabilityMeasurementDict]
    performance: NotRequired[PerformanceMeasurementDict]
