from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLogAnomalyDetectorRequest(SdkBaseModel):
    anomaly_detector_arn: str = Field(alias="anomalyDetectorArn")
    """The ARN of the anomaly detector to delete. You can find the ARNs of log anomaly detectors in your account by
    using the ListLogAnomalyDetectors operation."""


class DeleteLogAnomalyDetectorRequestDict(TypedDict):
    anomaly_detector_arn: str
