from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly import Anomaly, AnomalyDict


class ListAnomaliesResponse(SdkBaseModel):
    anomalies: Optional[list[Anomaly]] = UNSET
    """An array of structures, where each structure contains information about one anomaly that a log anomaly detector
    has found."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")


class ListAnomaliesResponseDict(TypedDict):
    anomalies: NotRequired[list[AnomalyDict]]
    next_token: NotRequired[str]
