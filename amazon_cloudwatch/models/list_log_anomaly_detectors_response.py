from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logs_anomaly_detector import LogsAnomalyDetector, LogsAnomalyDetectorDict


class ListLogAnomalyDetectorsResponse(SdkBaseModel):
    anomaly_detectors: Optional[list[LogsAnomalyDetector]] = Field(default=UNSET, alias="anomalyDetectors")
    """An array of structures, where each structure in the array contains information about one anomaly detector."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListLogAnomalyDetectorsResponseDict(TypedDict):
    anomaly_detectors: NotRequired[list[LogsAnomalyDetectorDict]]
    next_token: NotRequired[str]
