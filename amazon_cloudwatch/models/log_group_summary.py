from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_group_class_log_group_summary import LogGroupClassLogGroupSummaryOrStr


class LogGroupSummary(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group."""

    log_group_arn: Optional[str] = Field(default=UNSET, alias="logGroupArn")
    """The Amazon Resource Name (ARN) of the log group."""

    log_group_class: Optional[LogGroupClassLogGroupSummaryOrStr] = Field(default=UNSET, alias="logGroupClass")
    """The log group class for this log group. For details about the features supported by each log group class, see Log
    classes"""


class LogGroupSummaryDict(TypedDict):
    log_group_name: NotRequired[str]
    log_group_arn: NotRequired[str]
    log_group_class: NotRequired[LogGroupClassLogGroupSummaryOrStr]
