from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict


class SingleMetricAnomalyDetector(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """If the CloudWatch metric that provides the time series that the anomaly detector uses as input is in another
    account, specify that account ID here. If you omit this parameter, the current account is used."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the metric to create the anomaly detection model for."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric to create the anomaly detection model for."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The metric dimensions to create the anomaly detection model for."""

    stat: Optional[str] = Field(default=UNSET, alias="Stat")
    """The statistic to use for the metric and anomaly detection model."""


class SingleMetricAnomalyDetectorDict(TypedDict):
    account_id: NotRequired[str]
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    stat: NotRequired[str]
