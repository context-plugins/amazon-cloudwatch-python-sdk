from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_group_class import LogGroupClassOrStr


class CreateLogGroupRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """A name for the log group."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN) of the KMS key to use when encrypting log data. For more information, see Amazon
    Resource Names."""

    tags: Optional[dict[str, str]] = UNSET
    """The key-value pairs to use for the tags. You can grant users access to certain log groups while preventing them
    from accessing other log groups. To do so, tag your groups and use IAM policies that refer to those tags. To assign
    tags when you create a log group, you must have either the logs:TagResource or logs:TagLogGroup permission. For more
    information about tagging, see Tagging Amazon Web Services resources. For more information about using tags to
    control access, see Controlling access to Amazon Web Services resources using tags."""

    log_group_class: Optional[LogGroupClassOrStr] = Field(default=UNSET, alias="logGroupClass")
    """Use this parameter to specify the log group class for this log group. There are four classes: The Standard log
    class supports all CloudWatch Logs features. The Infrequent Access log class supports a subset of CloudWatch Logs
    features and incurs lower costs. The Essentials log class supports a subset of CloudWatch Logs features and incurs
    lower costs. Use the Delivery log class only for delivering Lambda logs to store in Amazon S3 or Amazon Data
    Firehose. Log events in log groups in the Delivery class are kept in CloudWatch Logs for only one day. This log
    class doesn't offer rich CloudWatch Log"""

    deletion_protection_enabled: Optional[bool] = Field(default=UNSET, alias="deletionProtectionEnabled")
    """Use this parameter to enable deletion protection for the new log group. When enabled on a log group, deletion
    protection blocks all deletion operations until it is explicitly disabled. By default log groups are created without
    deletion protection enabled."""


class CreateLogGroupRequestDict(TypedDict):
    log_group_name: str
    kms_key_id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    log_group_class: NotRequired[LogGroupClassOrStr]
    deletion_protection_enabled: NotRequired[bool]
