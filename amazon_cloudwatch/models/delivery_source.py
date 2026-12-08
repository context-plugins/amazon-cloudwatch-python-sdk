from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_cloud_watch_delivery_source_api import StatusAmazonCloudWatchDeliverySourceApiOrStr
from .enums.status_reason import StatusReasonOrStr


class DeliverySource(SdkBaseModel):
    name: Optional[str] = UNSET
    """The unique name of the delivery source."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) that uniquely identifies this delivery source."""

    resource_arns: Optional[list[str]] = Field(default=UNSET, alias="resourceArns")
    """This array contains the ARN of the Amazon Web Services resource that sends logs and is represented by this
    delivery source. Currently, only one ARN can be in the array."""

    service: Optional[str] = UNSET
    """The Amazon Web Services service that is sending logs."""

    log_type: Optional[str] = Field(default=UNSET, alias="logType")
    """The type of log that the source is sending. For valid values for this parameter, see the documentation for the
    source service."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags that have been assigned to this delivery source."""

    delivery_source_configuration: Optional[dict[str, str]] = Field(default=UNSET, alias="deliverySourceConfiguration")
    """The map of key-value pairs that configure the delivery source."""

    status: Optional[StatusAmazonCloudWatchDeliverySourceApiOrStr] = UNSET
    """The status of the delivery source. A delivery source can have the status ACTIVE or INACTIVE. Note: This value is
    defined for selective log types."""

    status_reason: Optional[StatusReasonOrStr] = Field(default=UNSET, alias="statusReason")
    """The reason for the status of the delivery source. A status reason of RESOURCE_DELETED indicates that the resource
    associated with the delivery source has been deleted. Note: This value is defined for selective log types."""


class DeliverySourceDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    resource_arns: NotRequired[list[str]]
    service: NotRequired[str]
    log_type: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    delivery_source_configuration: NotRequired[dict[str, str]]
    status: NotRequired[StatusAmazonCloudWatchDeliverySourceApiOrStr]
    status_reason: NotRequired[StatusReasonOrStr]
