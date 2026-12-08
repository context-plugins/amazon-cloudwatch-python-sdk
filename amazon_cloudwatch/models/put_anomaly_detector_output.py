from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutAnomalyDetectorOutput(SdkBaseModel):
    anomaly_detector_id: Optional[str] = Field(default=UNSET, alias="AnomalyDetectorId")
    """The unique identifier of the anomaly detector that you created or updated."""


class PutAnomalyDetectorOutputDict(TypedDict):
    anomaly_detector_id: NotRequired[str]
