from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.evaluation_frequency_variant_sefofo import EvaluationFrequencyVariantSefofoOrStr


class UpdateLogAnomalyDetectorRequest(SdkBaseModel):
    anomaly_detector_arn: str = Field(alias="anomalyDetectorArn")
    """The ARN of the anomaly detector that you want to update."""

    evaluation_frequency: Optional[EvaluationFrequencyVariantSefofoOrStr] = Field(
        default=UNSET, alias="evaluationFrequency"
    )
    """Specifies how often the anomaly detector runs and look for anomalies. Set this value according to the frequency
    that the log group receives new logs. For example, if the log group receives new log events every 10 minutes, then
    setting evaluationFrequency to FIFTEEN_MIN might be appropriate."""

    filter_pattern: Optional[str] = Field(default=UNSET, alias="filterPattern")
    anomaly_visibility_time: Optional[int] = Field(default=UNSET, alias="anomalyVisibilityTime")
    """The number of days to use as the life cycle of anomalies. After this time, anomalies are automatically baselined
    and the anomaly detector model will treat new occurrences of similar event as normal. Therefore, if you do not
    correct the cause of an anomaly during this time, it will be considered normal going forward and will not be
    detected."""

    enabled: bool
    """Use this parameter to pause or restart the anomaly detector."""


class UpdateLogAnomalyDetectorRequestDict(TypedDict):
    anomaly_detector_arn: str
    evaluation_frequency: NotRequired[EvaluationFrequencyVariantSefofoOrStr]
    filter_pattern: NotRequired[str]
    anomaly_visibility_time: NotRequired[int]
    enabled: bool
