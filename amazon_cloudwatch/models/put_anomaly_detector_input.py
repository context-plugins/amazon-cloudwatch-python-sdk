from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_detector_configuration import AnomalyDetectorConfiguration, AnomalyDetectorConfigurationDict
from .dimension import Dimension, DimensionDict
from .metric_characteristics import MetricCharacteristics, MetricCharacteristicsDict
from .metric_math_anomaly_detector import MetricMathAnomalyDetector, MetricMathAnomalyDetectorDict
from .single_metric_anomaly_detector import SingleMetricAnomalyDetector, SingleMetricAnomalyDetectorDict


class PutAnomalyDetectorInput(SdkBaseModel):
    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the metric to create the anomaly detection model for."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric to create the anomaly detection model for."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The metric dimensions to create the anomaly detection model for."""

    stat: Optional[str] = Field(default=UNSET, alias="Stat")
    """The statistic to use for the metric and the anomaly detection model."""

    configuration: Optional[AnomalyDetectorConfiguration] = Field(default=UNSET, alias="Configuration")
    metric_characteristics: Optional[MetricCharacteristics] = Field(default=UNSET, alias="MetricCharacteristics")
    single_metric_anomaly_detector: Optional[SingleMetricAnomalyDetector] = Field(
        default=UNSET, alias="SingleMetricAnomalyDetector"
    )
    metric_math_anomaly_detector: Optional[MetricMathAnomalyDetector] = Field(
        default=UNSET, alias="MetricMathAnomalyDetector"
    )


class PutAnomalyDetectorInputDict(TypedDict):
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    stat: NotRequired[str]
    configuration: NotRequired[AnomalyDetectorConfigurationDict]
    metric_characteristics: NotRequired[MetricCharacteristicsDict]
    single_metric_anomaly_detector: NotRequired[SingleMetricAnomalyDetectorDict]
    metric_math_anomaly_detector: NotRequired[MetricMathAnomalyDetectorDict]
