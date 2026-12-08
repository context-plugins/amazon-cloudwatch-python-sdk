from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateLogAnomalyDetectorResponse(SdkBaseModel):
    anomaly_detector_arn: Optional[str] = Field(default=UNSET, alias="anomalyDetectorArn")
    """The ARN of the log anomaly detector that you just created."""


class CreateLogAnomalyDetectorResponseDict(TypedDict):
    anomaly_detector_arn: NotRequired[str]
