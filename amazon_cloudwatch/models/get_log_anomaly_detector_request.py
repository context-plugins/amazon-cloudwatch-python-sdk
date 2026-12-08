from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetLogAnomalyDetectorRequest(SdkBaseModel):
    anomaly_detector_arn: str = Field(alias="anomalyDetectorArn")
    """The ARN of the anomaly detector to retrieve information about. You can find the ARNs of log anomaly detectors in
    your account by using the ListLogAnomalyDetectors operation."""


class GetLogAnomalyDetectorRequestDict(TypedDict):
    anomaly_detector_arn: str
