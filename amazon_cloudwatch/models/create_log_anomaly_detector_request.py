from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.evaluation_frequency import EvaluationFrequencyOrStr


class CreateLogAnomalyDetectorRequest(SdkBaseModel):
    log_group_arn_list: list[str] = Field(alias="logGroupArnList")
    """An array containing the ARN of the log group that this anomaly detector will watch. You can specify only one log
    group ARN."""

    detector_name: Optional[str] = Field(default=UNSET, alias="detectorName")
    """A name for this anomaly detector."""

    evaluation_frequency: Optional[EvaluationFrequencyOrStr] = Field(default=UNSET, alias="evaluationFrequency")
    """Specifies how often the anomaly detector is to run and look for anomalies. Set this value according to the
    frequency that the log group receives new logs. For example, if the log group receives new log events every 10
    minutes, then 15 minutes might be a good setting for evaluationFrequency ."""

    filter_pattern: Optional[str] = Field(default=UNSET, alias="filterPattern")
    """You can use this parameter to limit the anomaly detection model to examine only log events that match the pattern
    you specify here. For more information, see Filter and Pattern Syntax."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """Optionally assigns a KMS key to secure this anomaly detector and its findings. If a key is assigned, the
    anomalies found and the model used by this detector are encrypted at rest with the key. If a key is assigned to an
    anomaly detector, a user must have permissions for both this key and for the anomaly detector to retrieve
    information about the anomalies that it finds. Make sure the value provided is a valid KMS key ARN. For more
    information about using a KMS key and to see the required IAM policy, see Use a KMS key with an anomaly detector."""

    anomaly_visibility_time: Optional[int] = Field(default=UNSET, alias="anomalyVisibilityTime")
    """The number of days to have visibility on an anomaly. After this time period has elapsed for an anomaly, it will
    be automatically baselined and the anomaly detector will treat new occurrences of a similar anomaly as normal.
    Therefore, if you do not correct the cause of an anomaly during the time period specified in anomalyVisibilityTime,
    it will be considered normal going forward and will not be detected as an anomaly."""

    tags: Optional[dict[str, str]] = UNSET
    """An optional list of key-value pairs to associate with the resource. For more information about tagging, see
    Tagging Amazon Web Services resources"""


class CreateLogAnomalyDetectorRequestDict(TypedDict):
    log_group_arn_list: list[str]
    detector_name: NotRequired[str]
    evaluation_frequency: NotRequired[EvaluationFrequencyOrStr]
    filter_pattern: NotRequired[str]
    kms_key_id: NotRequired[str]
    anomaly_visibility_time: NotRequired[int]
    tags: NotRequired[dict[str, str]]
