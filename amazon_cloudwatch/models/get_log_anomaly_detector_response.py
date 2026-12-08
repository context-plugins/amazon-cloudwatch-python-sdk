from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.anomaly_detector_status import AnomalyDetectorStatusOrStr
from .enums.evaluation_frequency_variant_sefofo import EvaluationFrequencyVariantSefofoOrStr


class GetLogAnomalyDetectorResponse(SdkBaseModel):
    detector_name: Optional[str] = Field(default=UNSET, alias="detectorName")
    """The name of the log anomaly detector"""

    log_group_arn_list: Optional[list[str]] = Field(default=UNSET, alias="logGroupArnList")
    """An array of structures, where each structure contains the ARN of a log group associated with this anomaly
    detector."""

    evaluation_frequency: Optional[EvaluationFrequencyVariantSefofoOrStr] = Field(
        default=UNSET, alias="evaluationFrequency"
    )
    """Specifies how often the anomaly detector runs and look for anomalies. Set this value according to the frequency
    that the log group receives new logs. For example, if the log group receives new log events every 10 minutes, then
    setting evaluationFrequency to FIFTEEN_MIN might be appropriate."""

    filter_pattern: Optional[str] = Field(default=UNSET, alias="filterPattern")
    anomaly_detector_status: Optional[AnomalyDetectorStatusOrStr] = Field(default=UNSET, alias="anomalyDetectorStatus")
    """Specifies whether the anomaly detector is currently active. To change its status, use the enabled parameter in
    the UpdateLogAnomalyDetector operation."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ARN of the KMS key assigned to this anomaly detector, if any."""

    creation_time_stamp: Optional[int] = Field(default=UNSET, alias="creationTimeStamp")
    """The date and time when this anomaly detector was created."""

    last_modified_time_stamp: Optional[int] = Field(default=UNSET, alias="lastModifiedTimeStamp")
    """The date and time when this anomaly detector was most recently modified."""

    anomaly_visibility_time: Optional[int] = Field(default=UNSET, alias="anomalyVisibilityTime")
    """The number of days used as the life cycle of anomalies. After this time, anomalies are automatically baselined
    and the anomaly detector model will treat new occurrences of similar event as normal."""


class GetLogAnomalyDetectorResponseDict(TypedDict):
    detector_name: NotRequired[str]
    log_group_arn_list: NotRequired[list[str]]
    evaluation_frequency: NotRequired[EvaluationFrequencyVariantSefofoOrStr]
    filter_pattern: NotRequired[str]
    anomaly_detector_status: NotRequired[AnomalyDetectorStatusOrStr]
    kms_key_id: NotRequired[str]
    creation_time_stamp: NotRequired[int]
    last_modified_time_stamp: NotRequired[int]
    anomaly_visibility_time: NotRequired[int]
