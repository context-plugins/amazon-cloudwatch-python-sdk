from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration_template_delivery_config_values import (
    ConfigurationTemplateDeliveryConfigValues,
    ConfigurationTemplateDeliveryConfigValuesDict,
)
from .delivery_source_configuration_schema import (
    DeliverySourceConfigurationSchema,
    DeliverySourceConfigurationSchemaDict,
)
from .enums.allowed_output_format import AllowedOutputFormatOrStr
from .enums.delivery_destination_type_amazon_cloud_watch_operations_api import (
    DeliveryDestinationTypeAmazonCloudWatchOperationsApiOrStr,
)
from .record_field import RecordField, RecordFieldDict
from .s3_tables_integration import S3TablesIntegration, S3TablesIntegrationDict


class ConfigurationTemplate(SdkBaseModel):
    service: Optional[str] = UNSET
    """A string specifying which service this configuration template applies to. For more information about supported
    services see Enable logging from Amazon Web Services services.."""

    log_type: Optional[str] = Field(default=UNSET, alias="logType")
    """A string specifying which log type this configuration template applies to."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """A string specifying which resource type this configuration template applies to."""

    delivery_destination_type: Optional[DeliveryDestinationTypeAmazonCloudWatchOperationsApiOrStr] = Field(
        default=UNSET, alias="deliveryDestinationType"
    )
    """A string specifying which destination type this configuration template applies to."""

    default_delivery_config_values: Optional[ConfigurationTemplateDeliveryConfigValues] = Field(
        default=UNSET, alias="defaultDeliveryConfigValues"
    )
    allowed_fields: Optional[list[RecordField]] = Field(default=UNSET, alias="allowedFields")
    """The allowed fields that a caller can use in the recordFields parameter of a CreateDelivery or
    UpdateDeliveryConfiguration operation."""

    allowed_output_formats: Optional[list[AllowedOutputFormatOrStr]] = Field(
        default=UNSET, alias="allowedOutputFormats"
    )
    """The list of delivery destination output formats that are supported by this log source."""

    allowed_action_for_allow_vended_logs_delivery_for_resource: Optional[str] = Field(
        default=UNSET, alias="allowedActionForAllowVendedLogsDeliveryForResource"
    )
    """The action permissions that a caller needs to have to be able to successfully create a delivery source on the
    desired resource type when calling PutDeliverySource."""

    allowed_field_delimiters: Optional[list[str]] = Field(default=UNSET, alias="allowedFieldDelimiters")
    """The valid values that a caller can use as field delimiters when calling CreateDelivery or
    UpdateDeliveryConfiguration on a delivery that delivers in Plain, W3C, or Raw format."""

    allowed_suffix_path_fields: Optional[list[str]] = Field(default=UNSET, alias="allowedSuffixPathFields")
    """The list of variable fields that can be used in the suffix path of a delivery that delivers to an S3 bucket."""

    delivery_source_configuration: Optional[list[DeliverySourceConfigurationSchema]] = Field(
        default=UNSET, alias="deliverySourceConfiguration"
    )
    """The schema of the delivery source configuration that is available for this log type. Each element describes a
    configuration that can be set when calling PutDeliverySource, including the configuration name, type, and default
    value."""

    s3_tables_integration: Optional[S3TablesIntegration] = Field(default=UNSET, alias="s3TablesIntegration")


class ConfigurationTemplateDict(TypedDict):
    service: NotRequired[str]
    log_type: NotRequired[str]
    resource_type: NotRequired[str]
    delivery_destination_type: NotRequired[DeliveryDestinationTypeAmazonCloudWatchOperationsApiOrStr]
    default_delivery_config_values: NotRequired[ConfigurationTemplateDeliveryConfigValuesDict]
    allowed_fields: NotRequired[list[RecordFieldDict]]
    allowed_output_formats: NotRequired[list[AllowedOutputFormatOrStr]]
    allowed_action_for_allow_vended_logs_delivery_for_resource: NotRequired[str]
    allowed_field_delimiters: NotRequired[list[str]]
    allowed_suffix_path_fields: NotRequired[list[str]]
    delivery_source_configuration: NotRequired[list[DeliverySourceConfigurationSchemaDict]]
    s3_tables_integration: NotRequired[S3TablesIntegrationDict]
