from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.suppression_state import SuppressionStateOrStr


class ListAnomaliesRequest(SdkBaseModel):
    anomaly_detector_arn: Optional[str] = Field(default=UNSET, alias="anomalyDetectorArn")
    """Use this to optionally limit the results to only the anomalies found by a certain anomaly detector."""

    suppression_state: Optional[SuppressionStateOrStr] = Field(default=UNSET, alias="suppressionState")
    """You can specify this parameter if you want to the operation to return only anomalies that are currently either
    suppressed or unsuppressed."""

    limit: Optional[int] = UNSET
    """The maximum number of items to return. If you don't specify a value, the default maximum value of 50 items is
    used."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListAnomaliesRequestDict(TypedDict):
    anomaly_detector_arn: NotRequired[str]
    suppression_state: NotRequired[SuppressionStateOrStr]
    limit: NotRequired[int]
    next_token: NotRequired[str]
