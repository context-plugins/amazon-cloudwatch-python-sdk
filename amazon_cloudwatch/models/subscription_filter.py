from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.distribution import DistributionOrStr


class SubscriptionFilter(SdkBaseModel):
    filter_name: Optional[str] = Field(default=UNSET, alias="filterName")
    """The name of the subscription filter."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the log group."""

    filter_pattern: Optional[str] = Field(default=UNSET, alias="filterPattern")
    destination_arn: Optional[str] = Field(default=UNSET, alias="destinationArn")
    """The Amazon Resource Name (ARN) of the destination."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    distribution: Optional[DistributionOrStr] = UNSET
    apply_on_transformed_logs: Optional[bool] = Field(default=UNSET, alias="applyOnTransformedLogs")
    """This parameter is valid only for log groups that have an active log transformer. For more information about log
    transformers, see PutTransformer. If this value is true, the subscription filter is applied on the transformed
    version of the log events instead of the original ingested log events."""

    creation_time: Optional[int] = Field(default=UNSET, alias="creationTime")
    """The creation time of the subscription filter, expressed as the number of milliseconds after Jan 1, 1970 00:00:00
    UTC."""

    field_selection_criteria: Optional[str] = Field(default=UNSET, alias="fieldSelectionCriteria")
    """The filter expression that specifies which log events are processed by this subscription filter based on system
    fields. Returns the fieldSelectionCriteria value if it was specified when the subscription filter was created."""

    emit_system_fields: Optional[list[str]] = Field(default=UNSET, alias="emitSystemFields")
    """The list of system fields that are included in the log events sent to the subscription destination. Returns the
    emitSystemFields value if it was specified when the subscription filter was created."""


class SubscriptionFilterDict(TypedDict):
    filter_name: NotRequired[str]
    log_group_name: NotRequired[str]
    filter_pattern: NotRequired[str]
    destination_arn: NotRequired[str]
    role_arn: NotRequired[str]
    distribution: NotRequired[DistributionOrStr]
    apply_on_transformed_logs: NotRequired[bool]
    creation_time: NotRequired[int]
    field_selection_criteria: NotRequired[str]
    emit_system_fields: NotRequired[list[str]]
