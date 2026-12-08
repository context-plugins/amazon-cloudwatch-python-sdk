from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.anomaly_detector_status_logs_anomaly_detector import AnomalyDetectorStatusLogsAnomalyDetectorOrStr
from .enums.evaluation_frequency_logs_anomaly_detector import EvaluationFrequencyLogsAnomalyDetectorOrStr


class LogsAnomalyDetector(SdkBaseModel):
    anomaly_detector_arn: Optional[str] = Field(default=UNSET, alias="anomalyDetectorArn")
    """The ARN of the anomaly detector."""

    detector_name: Optional[str] = Field(default=UNSET, alias="detectorName")
    """The name of the anomaly detector."""

    log_group_arn_list: Optional[list[str]] = Field(default=UNSET, alias="logGroupArnList")
    """A list of the ARNs of the log groups that this anomaly detector watches."""

    evaluation_frequency: Optional[EvaluationFrequencyLogsAnomalyDetectorOrStr] = Field(
        default=UNSET, alias="evaluationFrequency"
    )
    """Specifies how often the anomaly detector runs and look for anomalies."""

    filter_pattern: Optional[str] = Field(default=UNSET, alias="filterPattern")
    anomaly_detector_status: Optional[AnomalyDetectorStatusLogsAnomalyDetectorOrStr] = Field(
        default=UNSET, alias="anomalyDetectorStatus"
    )
    """Specifies the current status of the anomaly detector. To pause an anomaly detector, use the enabled parameter in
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


class LogsAnomalyDetectorDict(TypedDict):
    anomaly_detector_arn: NotRequired[str]
    detector_name: NotRequired[str]
    log_group_arn_list: NotRequired[list[str]]
    evaluation_frequency: NotRequired[EvaluationFrequencyLogsAnomalyDetectorOrStr]
    filter_pattern: NotRequired[str]
    anomaly_detector_status: NotRequired[AnomalyDetectorStatusLogsAnomalyDetectorOrStr]
    kms_key_id: NotRequired[str]
    creation_time_stamp: NotRequired[int]
    last_modified_time_stamp: NotRequired[int]
    anomaly_visibility_time: NotRequired[int]
