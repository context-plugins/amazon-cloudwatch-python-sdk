from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.value_type import ValueTypeOrStr


class DeliverySourceConfigurationSchema(SdkBaseModel):
    key_name: str = Field(alias="keyName")
    """The name of the configuration."""

    value_type: ValueTypeOrStr = Field(alias="valueType")
    """The data type of the configuration value. Valid values are string, boolean, int, double, and long."""

    default_value: str = Field(alias="defaultValue")
    """The default value of the configuration that is used when a value is not specified in a PutDeliverySource
    request."""

    supported_values: Optional[list[str]] = Field(default=UNSET, alias="supportedValues")
    """The list of allowed values for the configuration. Empty for free-form configuration."""

    min_value: Optional[float] = Field(default=UNSET, alias="minValue")
    """The minimum numeric value allowed for the configuration. This applies only when the valueType is a numeric
    type."""

    max_value: Optional[float] = Field(default=UNSET, alias="maxValue")
    """The maximum numeric value allowed for the configuration. This applies only when the valueType is a numeric
    type."""


class DeliverySourceConfigurationSchemaDict(TypedDict):
    key_name: str
    value_type: ValueTypeOrStr
    default_value: str
    supported_values: NotRequired[list[str]]
    min_value: NotRequired[float]
    max_value: NotRequired[float]
