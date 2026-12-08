from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .metric_math_anomaly_detector import MetricMathAnomalyDetector, MetricMathAnomalyDetectorDict
from .single_metric_anomaly_detector import SingleMetricAnomalyDetector, SingleMetricAnomalyDetectorDict


class DeleteAnomalyDetectorInput(SdkBaseModel):
    anomaly_detector_id: Optional[str] = Field(default=UNSET, alias="AnomalyDetectorId")
    """Specifies the unique identifier of the anomaly detector to delete. If you specify this parameter, you do not need
    to specify a metric to identify the detector."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace associated with the anomaly detection model to delete."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The metric name associated with the anomaly detection model to delete."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The metric dimensions associated with the anomaly detection model to delete."""

    stat: Optional[str] = Field(default=UNSET, alias="Stat")
    """The statistic associated with the anomaly detection model to delete."""

    single_metric_anomaly_detector: Optional[SingleMetricAnomalyDetector] = Field(
        default=UNSET, alias="SingleMetricAnomalyDetector"
    )
    metric_math_anomaly_detector: Optional[MetricMathAnomalyDetector] = Field(
        default=UNSET, alias="MetricMathAnomalyDetector"
    )


class DeleteAnomalyDetectorInputDict(TypedDict):
    anomaly_detector_id: NotRequired[str]
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    stat: NotRequired[str]
    single_metric_anomaly_detector: NotRequired[SingleMetricAnomalyDetectorDict]
    metric_math_anomaly_detector: NotRequired[MetricMathAnomalyDetectorDict]
