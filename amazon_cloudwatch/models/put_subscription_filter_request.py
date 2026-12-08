from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.distribution_put_subscription_filter_request import DistributionPutSubscriptionFilterRequestOrStr


class PutSubscriptionFilterRequest(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The name of the log group."""

    filter_name: str = Field(alias="filterName")
    """A name for the subscription filter. If you are updating an existing filter, you must specify the correct name in
    filterName. To find the name of the filter currently associated with a log group, use
    DescribeSubscriptionFilters."""

    filter_pattern: str = Field(alias="filterPattern")
    """A filter pattern for subscribing to a filtered stream of log events."""

    destination_arn: str = Field(alias="destinationArn")
    """The ARN of the destination to deliver matching log events to. Currently, the supported destinations are: An
    Amazon Kinesis stream belonging to the same account as the subscription filter, for same-account delivery. A logical
    destination (specified using an ARN) belonging to a different account, for cross-account delivery. If you're setting
    up a cross-account subscription, the destination must have an IAM policy associated with it. The IAM policy must
    allow the sender to send logs to the destination. For more information, see PutDestinationPolicy. A Kinesis Data
    Firehose delivery stream belongi"""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of an IAM role that grants CloudWatch Logs permissions to deliver ingested log events to the destination
    stream. You don't need to provide the ARN when you are working with a logical destination for cross-account
    delivery."""

    distribution: Optional[DistributionPutSubscriptionFilterRequestOrStr] = UNSET
    """The method used to distribute log data to the destination. By default, log data is grouped by log stream, but the
    grouping can be set to random for a more even distribution. This property is only applicable when the destination is
    an Amazon Kinesis data stream."""

    apply_on_transformed_logs: Optional[bool] = Field(default=UNSET, alias="applyOnTransformedLogs")
    """This parameter is valid only for log groups that have an active log transformer. For more information about log
    transformers, see PutTransformer. If the log group uses either a log-group level or account-level transformer, and
    you specify true, the subscription filter will be applied on the transformed version of the log events instead of
    the original ingested log events."""

    field_selection_criteria: Optional[str] = Field(default=UNSET, alias="fieldSelectionCriteria")
    """A filter expression that specifies which log events should be processed by this subscription filter based on
    system fields such as source account and source region. Uses selection criteria syntax with operators like =, !=,
    AND, OR, IN, NOT IN. Example: @aws.region NOT IN ["cn-north-1"] or @aws.account = "123456789012" AND @aws.region =
    "us-east-1". Maximum length: 2000 characters."""

    emit_system_fields: Optional[list[str]] = Field(default=UNSET, alias="emitSystemFields")
    """A list of system fields to include in the log events sent to the subscription destination. Valid values are
    @aws.account, @aws.region, and @source.log. These fields provide source information for centralized log data in the
    forwarded payload."""


class PutSubscriptionFilterRequestDict(TypedDict):
    log_group_name: str
    filter_name: str
    filter_pattern: str
    destination_arn: str
    role_arn: NotRequired[str]
    distribution: NotRequired[DistributionPutSubscriptionFilterRequestOrStr]
    apply_on_transformed_logs: NotRequired[bool]
    field_selection_criteria: NotRequired[str]
    emit_system_fields: NotRequired[list[str]]
