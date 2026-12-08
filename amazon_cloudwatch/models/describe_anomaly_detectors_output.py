from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_detector import AnomalyDetector, AnomalyDetectorDict


class DescribeAnomalyDetectorsOutput(SdkBaseModel):
    anomaly_detectors: Optional[list[AnomalyDetector]] = Field(default=UNSET, alias="AnomalyDetectors")
    """The list of anomaly detection models returned by the operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token that you can use in a subsequent operation to retrieve the next set of results."""


class DescribeAnomalyDetectorsOutputDict(TypedDict):
    anomaly_detectors: NotRequired[list[AnomalyDetectorDict]]
    next_token: NotRequired[str]
