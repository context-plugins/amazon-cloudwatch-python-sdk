from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.suppression_type import SuppressionTypeOrStr
from .suppression_period import SuppressionPeriod, SuppressionPeriodDict


class UpdateAnomalyRequest(SdkBaseModel):
    anomaly_id: Optional[str] = Field(default=UNSET, alias="anomalyId")
    """If you are suppressing or unsuppressing an anomaly, specify its unique ID here. You can find anomaly IDs by using
    the ListAnomalies operation."""

    pattern_id: Optional[str] = Field(default=UNSET, alias="patternId")
    """If you are suppressing or unsuppressing an pattern, specify its unique ID here. You can find pattern IDs by using
    the ListAnomalies operation."""

    anomaly_detector_arn: str = Field(alias="anomalyDetectorArn")
    """The ARN of the anomaly detector that this operation is to act on."""

    suppression_type: Optional[SuppressionTypeOrStr] = Field(default=UNSET, alias="suppressionType")
    """Use this to specify whether the suppression to be temporary or infinite. If you specify LIMITED, you must also
    specify a suppressionPeriod. If you specify INFINITE, any value for suppressionPeriod is ignored."""

    suppression_period: Optional[SuppressionPeriod] = Field(default=UNSET, alias="suppressionPeriod")
    baseline: Optional[bool] = UNSET
    """Set this to true to prevent CloudWatch Logs from displaying this behavior as an anomaly in the future. The
    behavior is then treated as baseline behavior. However, if similar but more severe occurrences of this behavior
    occur in the future, those will still be reported as anomalies. The default is false"""


class UpdateAnomalyRequestDict(TypedDict):
    anomaly_id: NotRequired[str]
    pattern_id: NotRequired[str]
    anomaly_detector_arn: str
    suppression_type: NotRequired[SuppressionTypeOrStr]
    suppression_period: NotRequired[SuppressionPeriodDict]
    baseline: NotRequired[bool]
