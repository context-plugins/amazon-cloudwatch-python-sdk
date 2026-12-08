from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.data_protection_status import DataProtectionStatusOrStr
from .enums.inherited_property import InheritedPropertyOrStr
from .enums.log_group_class_log_group import LogGroupClassLogGroupOrStr


class LogGroup(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The creation time of the log group, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""

    retention_in_days: Optional[int] = Field(default=UNSET, alias="retentionInDays")
    metric_filter_count: Optional[int] = Field(default=UNSET, alias="metricFilterCount")
    """The number of metric filters."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the log group. This version of the ARN includes a trailing :* after the log
    group name. Use this version to refer to the ARN in IAM policies when specifying permissions for most API actions.
    The exception is when specifying permissions for TagResource, UntagResource, and ListTagsForResource. The
    permissions for those three actions require the ARN version that doesn't include a trailing :*."""

    stored_bytes: Optional[int] = Field(default=UNSET, alias="storedBytes")
    """The number of bytes stored."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN) of the KMS key to use when encrypting log data."""

    data_protection_status: Optional[DataProtectionStatusOrStr] = Field(default=UNSET, alias="dataProtectionStatus")
    """Displays whether this log group has a protection policy, or whether it had one in the past. For more information,
    see PutDataProtectionPolicy."""

    inherited_properties: Optional[list[InheritedPropertyOrStr]] = Field(default=UNSET, alias="inheritedProperties")
    """Displays all the properties that this log group has inherited from account-level settings."""

    log_group_class: Optional[LogGroupClassLogGroupOrStr] = Field(default=UNSET, alias="logGroupClass")
    """This specifies the log group class for this log group. There are four classes: The Standard log class supports
    all CloudWatch Logs features. The Infrequent Access log class supports a subset of CloudWatch Logs features and
    incurs lower costs. The Essentials log class supports a subset of CloudWatch Logs features and incurs lower costs.
    Use the Delivery log class only for delivering Lambda logs to store in Amazon S3 or Amazon Data Firehose. Log events
    in log groups in the Delivery class are kept in CloudWatch Logs for only one day. This log class doesn't offer rich
    CloudWatch Logs capabilities"""

    log_group_arn: Optional[str] = Field(default=UNSET, alias="logGroupArn")
    """The Amazon Resource Name (ARN) of the log group. This version of the ARN doesn't include a trailing :* after the
    log group name. Use this version to refer to the ARN in the following situations: In the logGroupIdentifier input
    field in many CloudWatch Logs APIs. In the resourceArn field in tagging APIs In IAM policies, when specifying
    permissions for TagResource, UntagResource, and ListTagsForResource."""

    deletion_protection_enabled: Optional[bool] = Field(default=UNSET, alias="deletionProtectionEnabled")
    """Indicates whether deletion protection is enabled for this log group. When enabled, deletion protection blocks all
    deletion operations until it is explicitly disabled."""

    bearer_token_authentication_enabled: Optional[bool] = Field(default=UNSET, alias="bearerTokenAuthenticationEnabled")
    """Indicates whether bearer token authentication is enabled for this log group. When enabled, bearer token
    authentication is allowed on operations until it is explicitly disabled."""

    retention_policy_name: Optional[str] = Field(default=UNSET, alias="retentionPolicyName")
    """The name of the account-level retention policy that determines the retention period of this log group. This field
    is returned only when an account-level retention policy applies to the log group. When it is returned,
    retentionInDays shows the retention period from that policy instead of the retention period set on the log group. If
    the policy specifies that log events never expire, retentionInDays is not returned."""


class LogGroupDict(TypedDict):
    log_group_name: NotRequired[str]
    creation_time: NotRequired[int]
    retention_in_days: NotRequired[int]
    metric_filter_count: NotRequired[int]
    arn: NotRequired[str]
    stored_bytes: NotRequired[int]
    kms_key_id: NotRequired[str]
    data_protection_status: NotRequired[DataProtectionStatusOrStr]
    inherited_properties: NotRequired[list[InheritedPropertyOrStr]]
    log_group_class: NotRequired[LogGroupClassLogGroupOrStr]
    log_group_arn: NotRequired[str]
    deletion_protection_enabled: NotRequired[bool]
    bearer_token_authentication_enabled: NotRequired[bool]
    retention_policy_name: NotRequired[str]
