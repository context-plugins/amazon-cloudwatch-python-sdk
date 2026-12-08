from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricCharacteristics(SdkBaseModel):
    periodic_spikes: Optional[bool] = Field(default=UNSET, alias="PeriodicSpikes")
    """Set this parameter to true if values for this metric consistently include spikes that should not be considered to
    be anomalies. With this set to true, CloudWatch will expect to see spikes that occurred consistently during the
    model training period, and won't flag future similar spikes as anomalies."""


class MetricCharacteristicsDict(TypedDict):
    periodic_spikes: NotRequired[bool]
