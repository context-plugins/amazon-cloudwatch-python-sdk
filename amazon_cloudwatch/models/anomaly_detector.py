from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .anomaly_detector_configuration import AnomalyDetectorConfiguration, AnomalyDetectorConfigurationDict
from .dimension import Dimension, DimensionDict
from .enums.state_value_amazon_cloud_watch_anomaly_detector_api import StateValueAmazonCloudWatchAnomalyDetectorApiOrStr
from .metric_characteristics import MetricCharacteristics, MetricCharacteristicsDict
from .metric_math_anomaly_detector import MetricMathAnomalyDetector, MetricMathAnomalyDetectorDict
from .single_metric_anomaly_detector import SingleMetricAnomalyDetector, SingleMetricAnomalyDetectorDict


class AnomalyDetector(SdkBaseModel):
    anomaly_detector_id: Optional[str] = Field(default=UNSET, alias="AnomalyDetectorId")
    """The unique identifier of the anomaly detector. The identifier does not restrict access to a specific anomaly
    detector in an IAM policy. Permissions for anomaly detector operations apply to all anomaly detectors in the
    account."""

    namespace: Optional[str] = Field(default=UNSET, alias="Namespace")
    """The namespace of the metric associated with the anomaly detection model."""

    metric_name: Optional[str] = Field(default=UNSET, alias="MetricName")
    """The name of the metric associated with the anomaly detection model."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The metric dimensions associated with the anomaly detection model."""

    stat: Optional[str] = Field(default=UNSET, alias="Stat")
    """The statistic associated with the anomaly detection model."""

    configuration: Optional[AnomalyDetectorConfiguration] = Field(default=UNSET, alias="Configuration")
    state_value: Optional[StateValueAmazonCloudWatchAnomalyDetectorApiOrStr] = Field(default=UNSET, alias="StateValue")
    """The current status of the anomaly detector's training."""

    metric_characteristics: Optional[MetricCharacteristics] = Field(default=UNSET, alias="MetricCharacteristics")
    single_metric_anomaly_detector: Optional[SingleMetricAnomalyDetector] = Field(
        default=UNSET, alias="SingleMetricAnomalyDetector"
    )
    metric_math_anomaly_detector: Optional[MetricMathAnomalyDetector] = Field(
        default=UNSET, alias="MetricMathAnomalyDetector"
    )


class AnomalyDetectorDict(TypedDict):
    anomaly_detector_id: NotRequired[str]
    namespace: NotRequired[str]
    metric_name: NotRequired[str]
    dimensions: NotRequired[list[DimensionDict]]
    stat: NotRequired[str]
    configuration: NotRequired[AnomalyDetectorConfigurationDict]
    state_value: NotRequired[StateValueAmazonCloudWatchAnomalyDetectorApiOrStr]
    metric_characteristics: NotRequired[MetricCharacteristicsDict]
    single_metric_anomaly_detector: NotRequired[SingleMetricAnomalyDetectorDict]
    metric_math_anomaly_detector: NotRequired[MetricMathAnomalyDetectorDict]
