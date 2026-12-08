from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delivery_destination_type_describe_configuration_templates_request import (
    DeliveryDestinationTypeDescribeConfigurationTemplatesRequestOrStr,
)


class DescribeConfigurationTemplatesRequest(SdkBaseModel):
    service: Optional[str] = UNSET
    """Use this parameter to filter the response to include only the configuration templates that apply to the Amazon
    Web Services service that you specify here."""

    log_types: Optional[list[str]] = Field(default=UNSET, alias="logTypes")
    """Use this parameter to filter the response to include only the configuration templates that apply to the log types
    that you specify here."""

    resource_types: Optional[list[str]] = Field(default=UNSET, alias="resourceTypes")
    """Use this parameter to filter the response to include only the configuration templates that apply to the resource
    types that you specify here."""

    delivery_destination_types: Optional[
        list[DeliveryDestinationTypeDescribeConfigurationTemplatesRequestOrStr]
    ] = Field(default=UNSET, alias="deliveryDestinationTypes")
    """Use this parameter to filter the response to include only the configuration templates that apply to the delivery
    destination types that you specify here."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    limit: Optional[int] = UNSET
    """Use this parameter to limit the number of configuration templates that are returned in the response."""


class DescribeConfigurationTemplatesRequestDict(TypedDict):
    service: NotRequired[str]
    log_types: NotRequired[list[str]]
    resource_types: NotRequired[list[str]]
    delivery_destination_types: NotRequired[list[DeliveryDestinationTypeDescribeConfigurationTemplatesRequestOrStr]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
